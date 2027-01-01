# Setelah `npm run build`: python3 tests/smoke.py (butuh playwright + chromium)
# Meniru WebViewAssetLoader: origin & path sama, semua request lain diblokir.
import pathlib, mimetypes
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2] / 'app/src/main/assets'
BASE = 'https://appassets.androidplatform.net/assets/'
errors, blocked, fails = [], [], []
def serve(route):
    url = route.request.url
    f = ROOT / url[len(BASE):].split('?')[0]
    if url.startswith(BASE) and f.is_file():
        return route.fulfill(path=str(f), content_type=mimetypes.guess_type(f.name)[0])
    blocked.append(url); route.abort()
def check(n, ok):
    print(('LULUS ' if ok else 'GAGAL ') + n); ok or fails.append(n)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader'])
    c = b.new_context(viewport={'width': 1280, 'height': 720}, has_touch=True)
    c.route('**/*', serve)
    pg = c.new_page()
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.on('console', lambda m: m.type == 'error' and 'touchcancel event' not in m.text and errors.append(m.text))
    pg.goto(BASE + 'game/index.html'); pg.wait_for_timeout(8000)  # pemanasan: renderer headless lambat di awal
    cdp = c.new_cdp_session(pg)
    W = "echoes.game.scene.getScene('World')"
    wait = pg.wait_for_timeout
    def reset():
        pg.evaluate(W + ".player.body.reset(160,560)"); wait(700)
    pos = lambda: pg.evaluate(f"[{W}.player.zone.x, {W}.player.zone.y]")
    def still():
        wait(400); a = pos(); wait(400); return abs(pos()[0] - a[0]) < 2
    def pt(x, y, i):
        r = pg.evaluate("(()=>{const r=echoes.game.canvas.getBoundingClientRect();return [r.x,r.y,r.width]})()")
        k = r[2] / 1280
        return {'x': r[0] + x * k, 'y': r[1] + y * k, 'id': i}
    touch = lambda kind, pts: cdp.send('Input.dispatchTouchEvent', {'type': kind, 'touchPoints': pts})
    reset(); a = pos(); pg.keyboard.down('d'); wait(500); pg.keyboard.up('d'); print('  dx', round(pos()[0] - a[0])); check('keyboard gerak', pos()[0] > a[0] + 80)
    reset(); a = pos(); pg.keyboard.down('Space'); wait(250); check('keyboard lompat', pos()[1] < a[1] - 50); pg.keyboard.up('Space')
    for w, h in [(1280, 720), (1604, 720), (800, 600)]:
        pg.set_viewport_size({'width': w, 'height': h}); wait(900); reset(); a = pos()
        r, j = pt(290, 600, 1), pt(1150, 590, 2)
        touch('touchStart', [r]); touch('touchStart', [r, j]); wait(250); m = pos()
        check(f'sentuh gerak+lompat {w}x{h}', m[0] > a[0] + 30 and m[1] < a[1] - 50)
        touch('touchEnd', []); check(f'lepas {w}x{h}', still())
    pg.set_viewport_size({'width': 1280, 'height': 720}); wait(900)
    reset(); touch('touchStart', [pt(290, 600, 1)]); wait(150); touch('touchCancel', []); check('touchcancel', still())
    reset(); pg.keyboard.down('d'); wait(150); pg.evaluate("window.dispatchEvent(new Event('blur'))"); check('blur saat tombol ditahan', still()); pg.keyboard.up('d')
    reset(); pg.keyboard.down('d'); wait(150); pg.evaluate("echoes.pause(true)"); wait(200); pg.evaluate("echoes.pause(false)")
    check('pause/resume: keyboard dibersihkan', still()); pg.keyboard.up('d')
    reset(); touch('touchStart', [pt(290, 600, 1)]); wait(150); pg.evaluate("echoes.pause(true)"); wait(200); pg.evaluate("echoes.pause(false)")
    check('pause/resume: sentuhan dibersihkan', still()); touch('touchEnd', [])
    check('aset termuat', pg.evaluate("['player','sky','far','mid','fore','ground','ledge','dust'].every(k=>echoes.game.textures.exists(k))"))
    def becomes(name):  # tunggu, karena renderer headless bisa lambat
        try:
            pg.wait_for_function(f"{W}.player.visual.anims.currentAnim.key === '{name}'", timeout=4000, polling=20); return True
        except Exception: return False
    reset(); check('anim idle', becomes('idle')); pg.keyboard.down('d'); check('anim run', becomes('run')); pg.keyboard.up('d')
    reset(); becomes('idle'); pg.keyboard.down('Space'); check('anim jump', becomes('jump')); pg.keyboard.up('Space')
    check('anim fall', becomes('fall')); check('anim land', becomes('land'))
    reset(); pg.keyboard.down('d'); wait(200); pg.screenshot(path='/tmp/shot.png'); pg.keyboard.up('d')
    check('tanpa error', not errors); check('tanpa request luar/aset hilang', not blocked)
    print(errors[:3], blocked[:3]); b.close()
raise SystemExit(1 if fails else 0)
