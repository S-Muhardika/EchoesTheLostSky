# Sumber asli aset. Jalankan: python3 art/build.py  (butuh cairosvg, pillow)
import cairosvg, io, math, pathlib
from PIL import Image
OUT = pathlib.Path(__file__).parent.parent / 'public/art'
INK = '#172435'
def render(body, w, h):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{body}</svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert('RGBA')
def path(d, fill, sw=3, extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def limb(x, y, a, b, l1, l2, col, w):
    kx, ky = x + l1*math.sin(a), y + l1*math.cos(a)
    ex, ey = kx + l2*math.sin(a+b), ky + l2*math.cos(a+b)
    d = f'M{x} {y}L{kx} {ky}L{ex} {ey}'
    line = lambda c, s: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="round"/>'
    return line(INK, w+6) + line(col, w), (ex, ey)
def wayfarer(bob=0, lean=0, legs=((.15,-.1),(-.15,-.1)), arms=((.35,.4),(-.3,.4)), cape=0, wave=0, squash=0, sword=.45):
    hy = 122 + bob + squash
    def boot(x, y): return path(f'M{x-6} {y-9}h11l9 7v5h-20z', '#1c2433', 2)
    back_leg, f1 = limb(92, hy, *legs[1], 27, 27, '#2c3a50', 13)
    front_leg, f2 = limb(100, hy, *legs[0], 27, 27, '#3a4a66', 14)
    back_arm, _ = limb(90, hy-36, *arms[1], 20, 19, '#46566e', 10)
    sy = hy-42
    tip = sy + 22 + cape
    g = path(f'M90 {sy}C68 {sy-4+wave} 50 {sy+8-wave+cape/2} 20 {tip+wave}L32 {tip+14-wave}L24 {tip+30+wave/2}C50 {sy+32+cape/2-wave} 70 {sy+26+wave} 94 {sy+20}Z', '#b3323f')
    g += back_arm + back_leg + boot(*f1) + front_leg + boot(*f2)
    g += f'<g transform="rotate({lean} 96 {hy})">'
    g += path(f'M82 {hy-44}Q96 {hy-52} 110 {hy-44}L115 {hy+6}L98 {hy+2}L78 {hy+10}Z', '#33475f')
    g += path(f'M84 {hy-6}L112 {hy-6}', 'none', 6) + path(f'M86 {hy-46}q14-10 24 2l-4 10q-10-8-20-2z', '#aab8c6', 2)
    g += path(f'M84 {hy-66}Q84 {hy-86} 102 {hy-85}Q117 {hy-82} 115 {hy-62}Q110 {hy-46} 96 {hy-48}Q85 {hy-52} 84 {hy-66}Z', '#f0d2b8', 2)
    g += path(f'M114 {hy-72}L104 {hy-74}L106 {hy-66}L96 {hy-70}L92 {hy-54}L{74-wave} {hy-58+cape/4}L82 {hy-68}L{72-wave} {hy-78+cape/5}L86 {hy-80}L90 {hy-92}L100 {hy-87}L112 {hy-90}L110 {hy-84}L119 {hy-78}Z', '#1d2230', 2)
    g += f'<ellipse cx="108" cy="{hy-62}" rx="2.3" ry="3.5" fill="{INK}"/></g>'
    arm, (hx, ay) = limb(100, hy-36, *arms[0], 20, 19, '#536680', 11)
    g += f'<g transform="rotate({-math.degrees(sword)} {hx} {ay})">' + path(f'M{hx-6} {ay-3}L{hx-52} {ay-4}L{hx-64} {ay}L{hx-52} {ay+4}L{hx-6} {ay+3}Z', '#cfe9ee', 2)
    g += path(f'M{hx-12} {ay}L{hx-50} {ay}', 'none', 1.5) + path(f'M{hx-6} {ay-9}v18M{hx-4} {ay}h12', 'none', 4) + '</g>' + arm
    return g
TAU = math.tau
def run(i):
    t = i/8*TAU
    return wayfarer(bob=-5*abs(math.cos(t)), lean=13, cape=-14, wave=7*math.sin(t*2), sword=.15+.08*math.sin(t),
        legs=[(.9*math.sin(u), -.2-1.2*max(0, math.cos(u))) for u in (t, t+math.pi)],
        arms=((-.75*math.sin(t), 1.0), (.75*math.sin(t), 1.0)))
frames = {
 'idle': [wayfarer(bob=1.8*math.sin(i/6*TAU), wave=4*math.sin(i/6*TAU-1), cape=10) for i in range(6)],
 'run': [run(i) for i in range(8)],
 'jump': [wayfarer(squash=s, bob=b, lean=l, legs=g, arms=a, cape=c, wave=3) for s,b,l,g,a,c in (
    (13,0,12,((.75,-1.35),(.1,-1.1)),((-.5,.9),(-.8,.5)),8), (0,-4,8,((.15,-.15),(-.35,-.1)),((1.3,.5),(-.9,.3)),20), (0,-7,6,((.7,-1.1),(-.25,-.5)),((1.5,.6),(-1.0,.3)),24))],
 'apex': [wayfarer(bob=-8, lean=2, legs=((.8,-1.4),(.2,-.9)), arms=((1.2,.6),(-1.2,-.3)), cape=c, wave=w, sword=.2) for c,w in ((2,4),(-4,-3))],
 'fall': [wayfarer(bob=-6, lean=7, legs=((.35,-.45),(-.3,-.15)), arms=((1.0,.5),(-1.7,-.2)), cape=-34, wave=6*math.sin(k*TAU/3), sword=.7) for k in range(3)],
 'land': [wayfarer(squash=s, lean=s/2, legs=((.3+s/22,-.6-s/11),(-.1-s/30,-.5-s/14)), arms=((.7,.5),(-.6,.5)), cape=c, sword=.1) for s,c in ((14,-20),(8,-2),(3,8))],
 'hard': [wayfarer(squash=s, lean=l, legs=((.3+s/20,-.6-s/10),(-.1-s/28,-.5-s/12)), arms=((a,.3),(-1.1,.2)), cape=c, sword=0) for s,l,a,c in ((24,22,.2,-26),(22,18,.3,-6),(12,9,.5,6),(4,3,.4,10))],
}
flat = [f for v in frames.values() for f in v]
sheet = Image.new('RGBA', (192*6, 192*math.ceil(len(flat)/6)))
for i, f in enumerate(flat):
    im = render(f, 192, 192)
    # kunci baseline kaki di y=176 untuk pose yang menapak
    if not 15 <= i < 22: 
        tmp = Image.new('RGBA', (192, 192)); tmp.paste(im, (0, 176 - im.getbbox()[3])); im = tmp
    sheet.paste(im, (i % 6 * 192, i // 6 * 192))
sheet.save(OUT/'player.png', optimize=True)
def save(name, body, w=1280, h=720): render(body, w, h).save(OUT/f'{name}.webp', quality=88, method=6)
def cloud(x, y, s, c, o): return f'<g transform="translate({x} {y}) scale({s})" opacity="{o}" fill="{c}"><path d="M0 40Q5 10 45 18Q60-14 100 0Q135-10 148 22Q190 16 195 40Q150 56 95 50Q40 58 0 40Z"/></g>'
def island(x, y, s, c, tower=False):
    t = f'<path d="M92-52h16v52H92zM86-52l14-22 14 22z"/><circle cx="100" cy="-38" r="6" fill="#f2c77b"/>' if tower else '<path d="M40 0v-22l18-14 18 14V0zM130 0l8-34 8 34z"/>'
    return f'<g transform="translate({x} {y}) scale({s})" fill="{c}">{t}<path d="M0 0Q100-14 200 0L168 26 142 34 118 92 98 52 76 78 58 36 26 28Z"/></g>'
save('sky', '<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#24364b"/><stop offset=".65" stop-color="#5d7f9e"/><stop offset="1" stop-color="#c8d8e5"/></linearGradient></defs><rect width="1280" height="720" fill="url(#s)"/>'
     + cloud(80,110,1.3,'#c8d8e5',.3) + cloud(560,210,2,'#c8d8e5',.22) + cloud(970,90,1,'#f2c77b',.28) + cloud(300,520,2.6,'#e8f0f5',.35) + cloud(820,580,2.2,'#e8f0f5',.4))
save('far', island(120,330,1.1,'#547390',True) + island(640,250,.6,'#6686a3') + island(940,390,.85,'#54728f'))
save('mid', island(40,520,1.8,'#3b5874') + island(700,560,2.2,'#35506b',True) + cloud(420,650,2,'#a9bfd2',.45))
save('fore', ''.join(f'<path d="M{x} 0q{d} {l/2} 0 {l}" fill="none" stroke="#1b2c40" stroke-width="4"/>' + ''.join(f'<ellipse cx="{x+d*.4*math.sin(k/l*3.1)}" cy="{k}" rx="10" ry="4" fill="#1b2c40" transform="rotate(30 {x} {k})"/>' for k in range(24,l,26)) for x,d,l in ((60,30,150),(96,-18,90),(700,22,70),(1190,-28,170),(1228,16,100))))
def stone(h):
    b = f'<rect width="256" height="{h}" fill="#52667c"/>'
    for x in range(0,256,64): b += path(f'M{x+2} 12h58l-4 {h-16}h-50z', '#63788e', 2)
    return b + f'<rect width="256" height="10" fill="#e7eef3"/><rect y="10" width="256" height="4" fill="#f2c77b"/><rect y="{h-4}" width="256" height="4" fill="{INK}"/>'
save('ground', stone(60), 256, 60); save('ledge', stone(32), 256, 32)
for name, icon in (('left','M92 48L52 75l40 27z'), ('right','M58 48l40 27-40 27z'), ('jump','M75 42l34 38H88v28H62V80H41z')):
    save('btn_'+name, f'<circle cx="75" cy="75" r="71" fill="{INK}" fill-opacity=".55" stroke="#f2c77b" stroke-width="3"/><path d="{icon}" fill="#e7eef3"/>', 150, 150)
save('dust', '<g fill="#e7eef3"><circle cx="16" cy="18" r="9"/><circle cx="30" cy="14" r="12"/><circle cx="45" cy="19" r="8"/></g>', 60, 32)
