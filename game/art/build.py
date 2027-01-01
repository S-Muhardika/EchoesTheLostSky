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
def wayfarer(bob=0, lean=0, legs=((.15,-.1),(-.15,-.1)), arms=((.35,.4),(-.3,.4)), scarf=0, squash=0):
    hy = 122 + bob + squash
    g = ''
    back_leg, _ = limb(92, hy, legs[1][0], legs[1][1], 27, 27, '#2c3f58', 13)
    back_arm, _ = limb(90, hy-36, arms[1][0], arms[1][1], 20, 19, '#3d5672', 10)
    g += back_arm + back_leg
    g += path(f'M88 {hy-40}C60 {hy-44} 46 {hy-34+scarf} 22 {hy-30+scarf*2}C44 {hy-22+scarf} 62 {hy-28} 90 {hy-30}Z', '#f2c77b')
    g += limb(100, hy, legs[0][0], legs[0][1], 27, 27, '#3a5272', 14)[0]
    g += f'<g transform="rotate({lean} 96 {hy})">'
    g += path(f'M82 {hy-44}Q96 {hy-52} 110 {hy-44}L116 {hy+8}L98 {hy+2}L74 {hy+12}Z', '#2f7f83')
    g += path(f'M84 {hy-6}L112 {hy-6}', 'none', 6)
    g += path(f'M78 {hy-62}Q76 {hy-90} 102 {hy-88}Q122 {hy-84} 118 {hy-60}Q112 {hy-42} 92 {hy-44}Z', '#24364b')
    g += path(f'M96 {hy-74}Q116 {hy-76} 115 {hy-60}Q110 {hy-48} 98 {hy-50}Q92 {hy-60} 96 {hy-74}Z', '#f3d9c0', 2)
    g += f'<ellipse cx="108" cy="{hy-63}" rx="2.5" ry="4" fill="{INK}"/></g>'
    arm, (hx, hhy) = limb(100, hy-36, arms[0][0], arms[0][1], 20, 19, '#4a6a8a', 11)
    g += path(f'M{hx-4} {hhy}L{hx-38} {hhy+26}L{hx-36} {hhy+31}L{hx+2} {hhy+8}Z', '#83e2d7') + arm
    return g
TAU = math.tau
frames = {
 'idle': [wayfarer(bob=1.5*math.sin(i/6*TAU), scarf=4*math.sin(i/6*TAU)) for i in range(6)],
 'run': [wayfarer(bob=-4*abs(math.cos(i/8*TAU)), lean=10, scarf=-8+5*math.sin(i/4*TAU),
          legs=[(.8*math.sin(t), -.2-1.0*max(0, math.cos(t))) for t in (i/8*TAU, i/8*TAU+math.pi)],
          arms=[(-.7*math.sin(i/8*TAU), .9), (.7*math.sin(i/8*TAU), .9)]) for i in range(8)],
 'jump': [wayfarer(bob=-k*3, lean=6, legs=((.3+k*.2,-.5-k*.3),(-.2,-.3-k*.2)), arms=((.8+k*.4,.6),(-.9,.3)), scarf=8+k*4) for k in range(3)],
 'fall': [wayfarer(bob=-6, legs=((.35,-.5),(-.35,-.2)), arms=((1.5,.3),(-1.5,-.3)), scarf=-20-k*6) for k in range(2)],
 'land': [wayfarer(squash=s, lean=s/2, legs=((.3+s/22,-.6-s/11),(-.1-s/30,-.5-s/14)), arms=((.7,.5),(-.6,.5)), scarf=-6) for s in (16, 9, 3)],
}
flat = [f for v in frames.values() for f in v]
sheet = Image.new('RGBA', (192*6, 192*math.ceil(len(flat)/6)))
for i, f in enumerate(flat):
    im = render(f, 192, 192)
    # kunci baseline kaki di y=176 untuk pose yang menapak
    if not 14 <= i < 19: 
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
