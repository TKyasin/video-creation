"""The 13 scenes. Each returns (css, svg_and_html, js). JS sees D (duration), C (line starts), E (line ends)."""
from art import (NOW, THEN, RED, PROFILE, paper_defs, woman, bride, hall, kuwait_towers, car, mansion,
                 kuwait_map_paths, arch_path, lattice)

ML = "'Noto Serif Malayalam', serif"
EN = "'Cormorant Garamond', serif"


def svg(p, inner, extra_defs=""):
    return (f'<svg id="{p}-svg" viewBox="0 0 1920 1080" width="1920" height="1080" '
            f'xmlns="http://www.w3.org/2000/svg">{paper_defs(p)}<defs>{extra_defs}</defs>{inner}</svg>')


# 1 ---------------------------------------------------------------- ruin
def ruin(p):
    clips, r, g = hall(p, "ruin")
    garland = [f'<g id="{p}-garland">']
    # torn garland: two strands with a gap
    import math
    for strand, (x0, x1) in enumerate([(620, 930), (1010, 1300)]):
        for k in range(14):
            x = x0 + (x1 - x0) * k / 13
            y = 900 + 26 * math.sin((x - 620) / 90) + (8 if strand else 0)
            col = "#C9862E" if k % 3 else "#E8DCC0"
            garland.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{15 if k % 3 else 12}" fill="{col}" stroke="#6B4A1F" stroke-width="3"/>')
    garland.append('<path d="M940 908 L960 930 L944 950" fill="none" stroke="#6B4A1F" stroke-width="4"/>')
    garland.append('<g fill="#C9862E"><ellipse cx="980" cy="960" rx="10" ry="6"/><ellipse cx="1060" cy="985" rx="9" ry="5"/>'
                   '<ellipse cx="880" cy="975" rx="9" ry="5"/></g></g>')
    door = (f'<g id="{p}-doorwrap"><g id="{p}-door">'
            f'<rect x="0" y="0" width="980" height="1080" fill="#4A3424"/>'
            f'<g stroke="#2E2016" stroke-width="10" fill="none"><rect x="90" y="90" width="340" height="400"/>'
            f'<rect x="530" y="90" width="340" height="400"/><rect x="90" y="590" width="340" height="400"/>'
            f'<rect x="530" y="590" width="340" height="400"/></g>'
            f'<circle cx="900" cy="560" r="22" fill="#2E2016"/></g></g>'
            f'<g id="{p}-door2"><rect x="980" y="0" width="940" height="1080" fill="#4A3424"/>'
            f'<g stroke="#2E2016" stroke-width="10" fill="none"><rect x="1070" y="90" width="340" height="400"/>'
            f'<rect x="1500" y="90" width="340" height="400"/><rect x="1070" y="590" width="340" height="400"/>'
            f'<rect x="1500" y="590" width="340" height="400"/></g></g>'
            f'<rect id="{p}-slit" x="968" y="0" width="24" height="1080" fill="{NOW["light"]}"/>')
    html = (f'<div id="{p}-cam" class="cam">' + svg(p, f'<g>{r}</g><g>{g}</g>' + "\n".join(garland) + door, clips)
            + '</div>'
            f'<div id="{p}-title" class="title"><div class="ml">ജിന്നുകളുടെ കല്യാണം</div>'
            f'<div class="rule"></div><div class="en">The Jinn Wedding</div></div>')
    css = f'''#{p}-title{{position:absolute;left:0;right:0;top:300px;text-align:center;color:{THEN["cream"]};opacity:0}}
#{p}-title .ml{{font-family:{ML};font-weight:700;font-size:150px;line-height:1.25;color:{THEN["cream"]};
  text-shadow:6px 8px 0 rgba(0,0,0,.45)}}
#{p}-title .rule{{width:520px;height:8px;margin:18px auto 22px;background:{RED}}}
#{p}-title .en{{font-family:{EN};font-weight:600;font-size:64px;letter-spacing:.08em;color:{THEN["lamp"]};
  text-shadow:4px 5px 0 rgba(0,0,0,.45)}}
#{p}-scrim{{position:absolute;inset:0;background:#0A0806;opacity:0}}'''
    html = html.replace(f'<div id="{p}-title"', f'<div id="{p}-scrim"></div><div id="{p}-title"')
    js = f'''
// the doors swing open on daylight
tl.fromTo("#{p}-door",{{scaleX:1}},{{scaleX:0.08,transformOrigin:"0% 50%",duration:1.6,ease:"power2.inOut"}},0.3);
tl.fromTo("#{p}-door2",{{scaleX:1}},{{scaleX:0.08,transformOrigin:"100% 50%",duration:1.6,ease:"power2.inOut"}},0.3);
tl.to("#{p}-slit",{{opacity:0,duration:0.4}},0.5);
// camera: drift past the doors, then push toward the torn garland
tl.fromTo("#{p}-cam",{{scale:1.12}},{{scale:1.0,duration:2.0,ease:"power2.out",transformOrigin:"50% 60%"}},0.3);
tl.to("#{p}-cam",{{scale:1.45,x:-20,y:-260,duration:E[2]-2.4,ease:"power1.inOut"}},2.4);
// the title burns in over a darkening frame
const tT=E[2]+0.2;
tl.to("#{p}-scrim",{{opacity:0.62,duration:0.8,ease:"power2.inOut"}},tT-0.3);
tl.fromTo("#{p}-title",{{opacity:0}},{{opacity:1,duration:0.01}},tT);
tl.fromTo("#{p}-title .ml",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.1,ease:"power2.out"}},tT);
tl.fromTo("#{p}-title .rule",{{scaleX:0}},{{scaleX:1,duration:0.7,ease:"expo.out"}},tT+0.7);
tl.fromTo("#{p}-title .en",{{opacity:0}},{{opacity:1,duration:0.6,ease:"power2.out"}},tT+0.9);
'''
    return css, html, js


# 2 ---------------------------------------------------------------- kuwait
def kuwait(p):
    main, bub, (cx, cy) = kuwait_map_paths()
    band = "".join(woman(200 + k * 70, 330, 190 - (0 if k == 2 else 30), "#0A1222", f'{p}-bw{k}', drum=(k == 2))
                   for k in range(5))
    photo = (f'<g transform="translate(1250,330)"><g id="{p}-photo">'
             f'<rect x="0" y="0" width="560" height="440" fill="#F1E6CF" filter="url(#{p}-sh)"/>'
             f'<rect x="28" y="28" width="504" height="340" fill="{THEN["wall"]}"/>'
             f'<g transform="translate(28,28)">'
             f'<path d="M0 340 L0 0 L504 0 L504 340 Z" fill="{THEN["wall"]}"/>'
             f'<path d="M180 60 C180 10 324 10 324 60 L324 340 L180 340 Z" fill="{THEN["deep"]}"/>'
             f'<rect x="0" y="300" width="504" height="40" fill="#16213A"/>'
             f'<g transform="translate(-60,10)">{band}</g></g>'
             f'</g></g>')
    inner = (f'<rect x="0" y="0" width="1920" height="1080" fill="#BFA27A"/>'
             f'<path d="M1320 0 L1920 0 L1920 1080 L1180 1080 C1260 900 1240 760 1300 620 C1330 520 1290 380 1320 0 Z" fill="#7D8A86"/>'
             f'<g id="{p}-kw"><path d="{main}" fill="#D8BE90" stroke="#3B2E22" stroke-width="5" filter="url(#{p}-sh)"/>'
             f'<path d="{bub}" fill="#D8BE90" stroke="#3B2E22" stroke-width="5" filter="url(#{p}-sh)"/></g>'
             f'<g id="{p}-pinwrap" transform="translate({cx:.0f},{cy:.0f})"><g id="{p}-pin">'
             f'<path d="M0 0 C-30 -40 -34 -60 -34 -76 C-34 -96 -18 -112 0 -112 C18 -112 34 -96 34 -76 C34 -60 30 -40 0 0 Z" fill="{RED}" filter="url(#{p}-shs)"/>'
             f'<circle cx="0" cy="-76" r="13" fill="#F1E6CF"/></g></g>'
             + photo)
    html = (f'<div id="{p}-cam" class="cam">' + svg(p, inner) + '</div>'
            f'<div id="{p}-label" class="label"><div class="ml">കുവൈത്ത്</div><div class="en">Kuwait · 1990s</div></div>')
    css = f'''#{p}-label{{position:absolute;left:190px;top:170px;color:#3B2E22}}
#{p}-label .ml{{font-family:{ML};font-weight:700;font-size:120px;line-height:1.3}}
#{p}-label .en{{font-family:{EN};font-weight:600;font-size:56px;letter-spacing:.06em}}'''
    js = f'''
tl.fromTo("#{p}-cam",{{scale:1.08}},{{scale:1,duration:2.2,ease:"power2.out"}},0);
tl.fromTo("#{p}-kw",{{scale:0.96,opacity:0.6}},{{scale:1,opacity:1,duration:1.2,ease:"expo.out",transformOrigin:"50% 50%"}},0.1);
tl.to("#{p}-cam",{{scale:1.05,duration:C[2]-2.2,ease:"power1.inOut"}},2.2);
tl.fromTo("#{p}-pin",{{y:-260,opacity:0}},{{y:0,opacity:1,duration:0.7,ease:"bounce.out"}},C[0]);
tl.fromTo("#{p}-label",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.9,ease:"power2.out"}},C[0]+0.2);
// a photograph of the band drops onto the map
tl.fromTo("#{p}-photo",{{y:-900,rotation:-14,opacity:1}},{{y:0,rotation:4,duration:1.0,ease:"expo.out",transformOrigin:"50% 50%"}},C[1]+0.3);
tl.to("#{p}-label",{{opacity:0,duration:0.4,ease:"power3.in"}},C[2]);
// push into the photograph: it becomes the next world
const px=1530, py=530;
tl.to("#{p}-cam",{{scale:3.6,x:(960-px)*3.6,y:(540-py)*3.6,duration:D-C[2],ease:"power3.in",transformOrigin:"50% 50%"}},C[2]);
'''
    return css, html, js


# 3 ---------------------------------------------------------------- noora
def noora(p):
    T = THEN
    band = []
    pos = [(560, 760, 330), (720, 770, 350), (1200, 770, 350), (1360, 760, 330), (1520, 740, 300)]
    fills = ["#0A1222", "#0E1730", "#0E1730", "#0A1222", "#0A1222"]
    for k, (x, y, h) in enumerate(pos):
        band.append(woman(x, y, h, fills[k], f'{p}-b{k}', drum=(k % 2 == 0)))
    inner = (f'<rect width="1920" height="1080" fill="{T["wall"]}"/>'
             f'<path d="{arch_path(960, 90, 700, 900)}" fill="{T["deep"]}"/>'
             f'<clipPath id="{p}-arch-clip"><path d="{arch_path(960, 90, 700, 900)}"/></clipPath>'
             + lattice(610, 90, 700, 900, T["gold"], 4, f'{p}-arch', 0.35) +
             f'<path d="{arch_path(960, 90, 700, 900)}" fill="none" stroke="{T["gold"]}" stroke-width="12"/>'
             f'<rect x="0" y="780" width="1920" height="300" fill="#16213A"/>'
             f'<g id="{p}-band">' + "".join(band) + '</g>'
             f'<g transform="translate(960,980) scale(2.15)"><g id="{p}-noora">'
             f'<g transform="translate(-50,-300)"><path d="M50 18 C30 18 25 38 28 58 C30 70 22 80 19 92 L81 92 C78 80 70 70 72 58 C75 38 70 18 50 18 Z M27 88 C20 130 18 172 13 220 C8 262 4 284 0 300 L100 300 C96 284 92 262 87 220 C82 172 80 130 73 88 Z" fill="#060B16"/>'
             f'<path d="M6 284 C40 290 60 290 94 284" fill="none" stroke="{T["gold"]}" stroke-width="4"/>'
             f'<g id="{p}-daf"><circle cx="50" cy="128" r="40" fill="#E9D7AE" stroke="#8A6A3A" stroke-width="7"/>'
             f'<circle cx="50" cy="128" r="30" fill="none" stroke="#C9A86A" stroke-width="2"/>'
             f'<g fill="{T["gold"]}"><circle cx="14" cy="128" r="5"/><circle cx="86" cy="128" r="5"/>'
             f'<circle cx="50" cy="92" r="5"/><circle cx="50" cy="164" r="5"/></g></g></g></g></g>'
             f'<g id="{p}-crowd" fill="#050913">' +
             "".join(f'<circle cx="{80 + k * 150}" cy="{1040 - (k % 2) * 18}" r="70"/>'
                     f'<rect x="{10 + k * 150}" y="{1040 - (k % 2) * 18}" width="140" height="80"/>' for k in range(13)) +
             '</g>')
    html = (f'<div id="{p}-cam" class="cam">' + svg(p, inner) + '</div>'
            f'<div id="{p}-name" class="label"><div class="ml">നൂറ തക്കാക്ക</div><div class="en">Noora Takkakah</div></div>')
    css = f'''#{p}-name{{position:absolute;left:150px;top:200px;color:{T["cream"]}}}
#{p}-name .ml{{font-family:{ML};font-weight:700;font-size:112px;line-height:1.3;color:{T["lamp"]};text-shadow:5px 6px 0 rgba(0,0,0,.5)}}
#{p}-name .en{{font-family:{EN};font-weight:600;font-size:54px;letter-spacing:.08em;text-shadow:4px 5px 0 rgba(0,0,0,.5)}}'''
    js = f'''
// arrive from the photograph: slightly large, settle
tl.fromTo("#{p}-cam",{{scale:1.55,y:-120}},{{scale:1.35,y:-60,duration:1.4,ease:"expo.out",transformOrigin:"50% 60%"}},0);
tl.fromTo("#{p}-name",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.0,ease:"power2.out"}},C[0]);
tl.to("#{p}-name",{{opacity:0,duration:0.4,ease:"power3.in"}},C[1]+1.4);
// pull back to reveal the band
tl.to("#{p}-cam",{{scale:1.0,y:0,duration:2.4,ease:"power2.inOut"}},C[1]);
// Noora plays: a hit every 0.5 s
for(let t=0.8;t<D-0.3;t+=0.5){{
  tl.fromTo("#{p}-daf",{{scale:0.94}},{{scale:1,duration:0.3,ease:"expo.out",transformOrigin:"50% 50%"}},t);
}}
// the band sways, offset, different amounts
[0,1,2,3,4].forEach(k=>{{
  for(let t=0.6+k*0.13;t<D-0.4;t+=1.0){{
    tl.to("#{p}-b"+k,{{rotation:(k%2?3:-3)*(1+k*0.15),duration:0.5,ease:"sine.inOut",transformOrigin:"50% 100%"}},t);
    tl.to("#{p}-b"+k,{{rotation:0,duration:0.5,ease:"sine.inOut",transformOrigin:"50% 100%"}},t+0.5);
  }}
}});
tl.fromTo("#{p}-crowd",{{y:200}},{{y:0,duration:1.4,ease:"expo.out"}},C[2]);
'''
    return css, html, js


# 4 ---------------------------------------------------------------- call
def call(p):
    T = THEN
    inner = (f'<rect width="1920" height="1080" fill="#1A2238"/>'
             f'<rect x="0" y="0" width="1920" height="680" fill="#202A44"/>'
             # wallpaper diamonds
             f'<g fill="none" stroke="#2C3858" stroke-width="3">' +
             "".join(f'<path d="M{x} {y - 40} L{x + 40} {y} L{x} {y + 40} L{x - 40} {y} Z"/>'
                     for x in range(0, 1960, 120) for y in range(40, 680, 120)) + '</g>'
             # clock
             f'<g transform="translate(1500,230)"><circle r="110" fill="{T["cream"]}" stroke="#6B4A1F" stroke-width="12" filter="url(#{p}-sh)"/>'
             f'<g id="{p}-hh"><rect x="-5" y="-60" width="10" height="64" fill="#1A2238"/></g>'
             f'<g id="{p}-mh"><rect x="-3" y="-88" width="6" height="92" fill="#1A2238"/></g><circle r="9" fill="{RED}"/></g>'
             # lamp light
             f'<path id="{p}-lamplight" d="M330 260 L470 260 L760 760 L40 760 Z" fill="{T["lamp"]}" opacity="0.18"/>'
             f'<path d="M330 260 L470 260 L520 360 L280 360 Z" fill="{T["gold"]}" filter="url(#{p}-sh)"/>'
             f'<rect x="392" y="360" width="16" height="300" fill="#3B2E22"/><rect x="330" y="650" width="140" height="22" fill="#3B2E22"/>'
             # table
             f'<rect x="0" y="672" width="1920" height="70" fill="#4A3424" filter="url(#{p}-sh)"/>'
             f'<rect x="0" y="742" width="1920" height="338" fill="#2E2016"/>'
             # notepad
             f'<g transform="translate(1180,560) rotate(-4)"><rect width="380" height="120" fill="#F1E6CF" filter="url(#{p}-shs)"/>'
             f'<g stroke="#B9A98A" stroke-width="2">' + "".join(f'<line x1="10" y1="{30 + k * 28}" x2="370" y2="{30 + k * 28}"/>' for k in range(4)) + '</g></g>'
             # phone base
             f'<g transform="translate(960,672)"><g id="{p}-phone">'
             f'<path d="M-200 0 L-160 -170 L160 -170 L200 0 Z" fill="#E6D8BC" filter="url(#{p}-sh)"/>'
             f'<rect x="-110" y="-150" width="220" height="110" rx="10" fill="#CDBD9C"/>'
             f'<g fill="#8F7E5E">' + "".join(f'<rect x="{-90 + c * 64}" y="{-140 + r * 26}" width="50" height="18" rx="4"/>'
                                             for c in range(3) for r in range(4)) + '</g>'
             f'<path id="{p}-cord" d="M190 -40 C260 -20 250 30 300 40" fill="none" stroke="#CDBD9C" stroke-width="9"/>'
             f'<g id="{p}-handset"><path d="M-230 -190 C-230 -240 -190 -250 -150 -230 L150 -230 C190 -250 230 -240 230 -190 '
             f'L190 -175 L150 -195 L-150 -195 L-190 -175 Z" fill="#E6D8BC" stroke="#8F7E5E" stroke-width="5"/></g>'
             f'</g></g>'
             f'<g id="{p}-rings" fill="none" stroke="{T["lamp"]}" stroke-width="6">'
             f'<path id="{p}-r0" d="M1180 260 C1220 300 1220 360 1180 400"/>'
             f'<path id="{p}-r1" d="M1230 220 C1290 290 1290 370 1230 440"/>'
             f'<path id="{p}-r2" d="M1280 180 C1360 280 1360 380 1280 480"/></g>')
    html = (f'<div id="{p}-cam" class="cam">' + svg(p, inner) + '</div>'
            f'<div id="{p}-note" class="note">ഇന്ന് രാത്രി</div>')
    css = f'''#{p}-note{{position:absolute;left:1240px;top:560px;font-family:{ML};font-weight:500;font-size:58px;
  color:#24305A;transform:rotate(-4deg);transform-origin:0 0}}'''
    js = f'''
tl.fromTo("#{p}-cam",{{scale:1.12,x:40}},{{scale:1.0,x:0,duration:D,ease:"power1.inOut",transformOrigin:"50% 60%"}},0);
tl.fromTo("#{p}-mh",{{rotation:200}},{{rotation:270,duration:D,ease:"none",transformOrigin:"50% 100%"}},0);
tl.set("#{p}-hh",{{rotation:270,transformOrigin:"50% 100%"}},0);
tl.set("#{p}-rings",{{opacity:0}},0);
// the phone rings: a seeded shake in bursts
let s=7; function rnd(){{s=(s*16807)%2147483647;return (s/2147483647)-0.5;}}
for(let b=0;b<3;b++){{
  const t0=C[0]-0.2+b*1.1;
  for(let i=0;i<8;i++) tl.to("#{p}-handset",{{rotation:rnd()*8,y:rnd()*10,duration:0.05,ease:"none",transformOrigin:"50% 100%"}},t0+i*0.05);
  tl.to("#{p}-handset",{{rotation:0,y:0,duration:0.08}},t0+0.42);
}}
// the receiver lifts out of frame
tl.to("#{p}-handset",{{y:-700,x:260,rotation:-18,duration:0.7,ease:"power3.in",transformOrigin:"50% 50%"}},C[1]-0.3);
tl.to("#{p}-cord",{{attr:{{d:"M190 -40 C300 -300 320 -500 420 -700"}},duration:0.7,ease:"power3.in"}},C[1]-0.3);
// a woman's voice: arcs from where the receiver went
tl.set("#{p}-rings",{{opacity:1}},C[1]+0.3);
["0","1","2"].forEach((k,i)=>{{
  tl.fromTo("#{p}-r"+k,{{opacity:0}},{{opacity:1,duration:0.25}},C[1]+0.3+i*0.18);
  tl.to("#{p}-r"+k,{{opacity:0.25,duration:0.6}},C[1]+0.9+i*0.18);
}});
// "tonight" is written on the notepad
tl.fromTo("#{p}-note",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.2,ease:"power1.inOut"}},C[2]+1.2);
'''
    return css, html, js


# 5 ---------------------------------------------------------------- drive
def drive(p):
    T = THEN
    dunes = [("#0E1830", 640, 70, "dn0"), ("#0B142A", 760, 90, "dn1"), ("#081022", 880, 110, "dn2")]
    inner = [f'<radialGradient id="{p}-sky" cx="50%" cy="100%" r="90%"><stop offset="0" stop-color="#243659"/>'
             f'<stop offset="1" stop-color="#0A1222"/></radialGradient>'
             f'<rect width="1920" height="1080" fill="url(#{p}-sky)"/>',
             f'<g transform="translate(1540,190)"><path d="M0 -70 A70 70 0 1 0 0 70 A54 54 0 1 1 0 -70 Z" fill="{T["cream"]}" transform="rotate(25)"/></g>',
             f'<g id="{p}-city">' + kuwait_towers(560, 650, 0.9, "#1A2846", f'{p}-towers') +
             "".join(f'<rect x="{200 + k * 70}" y="{650 - (k * 37 % 130) - 60}" width="56" height="{(k * 37 % 130) + 60}" fill="#1A2846"/>'
                     for k in range(12) if k not in (5, 6)) + '</g>',
             f'<g transform="translate(1500,650) scale(0.32)">{mansion(f"{p}-house", lit=True)}</g>']
    for k, (col, y, a, nm) in enumerate(dunes):
        d = f"M-400 {y} " + " ".join(f"Q {-200 + i * 400} {y - a if i % 2 == 0 else y + a / 3} {i * 400} {y}" for i in range(0, 8)) + f" L3200 1080 L-400 1080 Z"
        inner.append(f'<g id="{p}-{nm}"><path d="{d}" fill="{col}"/></g>')
        if k == 1:
            inner.append(f'<g id="{p}-road"><rect x="-400" y="860" width="3600" height="60" fill="#1D2638"/>'
                         + "".join(f'<rect x="{-400 + i * 160}" y="886" width="80" height="8" fill="#9C8A64"/>' for i in range(24)) + '</g>'
                         f'<path id="{p}-beam" d="M1135 800 L1560 760 L1560 880 Z" fill="{T["lamp"]}" opacity="0.22"/>'
                         f'<g transform="translate(790,770)">{car(f"{p}-car")}</g>')
    html = f'<div id="{p}-cam" class="cam">' + svg(p, "\n".join(inner)) + '</div>'
    js = f'''
// parallax: far dunes slow, near dunes fast; the car holds the middle
tl.fromTo("#{p}-dn0",{{x:0}},{{x:-300,duration:D,ease:"none"}},0);
tl.fromTo("#{p}-dn1",{{x:0}},{{x:-800,duration:D,ease:"none"}},0);
tl.fromTo("#{p}-road",{{x:0}},{{x:-1600,duration:D,ease:"none"}},0);
tl.fromTo("#{p}-dn2",{{x:0}},{{x:-1800,duration:D,ease:"none"}},0);
for(let t=0;t<D;t+=0.4) tl.to("#{p}-car",{{y:(Math.round(t*10)%3)-1,duration:0.2,ease:"sine.inOut"}},t);
// the city falls behind
tl.fromTo("#{p}-city",{{x:0,opacity:1}},{{x:-700,opacity:0,duration:E[1]-C[1]+1.5,ease:"power2.in"}},C[1]-0.5);
// the house appears far away, lit
tl.fromTo("#{p}-house",{{opacity:0,y:60}},{{opacity:1,y:0,duration:1.6,ease:"expo.out"}},C[2]);
tl.fromTo("#{p}-cam",{{scale:1,x:0,y:0}},{{scale:1.0,duration:0.1}},0);
tl.to("#{p}-cam",{{scale:2.1,x:-1000,y:120,duration:D-C[2]-0.2,ease:"power2.inOut",transformOrigin:"50% 50%"}},C[2]+0.2);
'''
    return "", html, js


# 6 ---------------------------------------------------------------- wedding (rebuild)
def wedding(p):
    clips, r, g = hall(p, "ruin")
    inner = f'<g>{r}</g><g>{g}</g>' + woman(250, 1150, 520, "#060B16", f'{p}-noora', drum=True) + \
        f'<circle id="{p}-hit" cx="250" cy="855" r="60" fill="none" stroke="{THEN["lamp"]}" stroke-width="6" opacity="0"/>'
    html = f'<div id="{p}-cam" class="cam">' + svg(p, inner, clips) + '</div>'
    js = f'''
// start on the ruin, exactly as the film opened
tl.set("#{p}-gold",{{opacity:1}},0);
tl.fromTo("#{p}-gold",{{clipPath:"circle(0% at 50% 62%)"}},{{clipPath:"circle(110% at 50% 62%)",duration:2.4,ease:"power2.inOut"}},0.4);
tl.to("#{p}-ruin",{{opacity:0,duration:0.6}},2.4);
// lanterns drop in with one swing
[0,1,2,3].forEach(k=>{{
  tl.fromTo("#{p}-lan"+k,{{y:-520}},{{y:0,duration:0.9,ease:"back.out(1.6)"}},0.9+k*0.12);
  tl.fromTo("#{p}-lan"+k,{{rotation:(k%2?6:-6)}},{{rotation:0,duration:1.6,ease:"elastic.out(1,0.4)",transformOrigin:"50% 0%"}},1.5+k*0.12);
}});
tl.fromTo("#{p}-carpet",{{scaleX:0}},{{scaleX:1,duration:1.2,ease:"expo.out",transformOrigin:"50% 100%"}},1.2);
// guests rise from the floor, staggered
for(let k=0;k<8;k++) tl.fromTo("#{p}-g"+k,{{y:320,opacity:0}},{{y:0,opacity:1,duration:1.0,ease:"expo.out"}},C[1]-0.4+[3,1,5,0,2,6,4,7][k]*0.12);
tl.fromTo("#{p}-dais",{{opacity:0}},{{opacity:1,duration:0.5}},C[1]+0.6);
tl.fromTo("#{p}-bride",{{y:60,opacity:0}},{{y:0,opacity:1,duration:1.4,ease:"expo.out"}},C[1]+0.9);
// camera: hold wide for the rebuild, then glide toward the bride
tl.fromTo("#{p}-cam",{{scale:1.0}},{{scale:1.0,duration:0.1}},0);
tl.to("#{p}-cam",{{scale:1.25,y:40,duration:C[2]-0.6-C[1],ease:"power2.inOut",transformOrigin:"50% 55%"}},C[1]);
// Noora rises into the foreground and strikes the first beat
tl.fromTo("#{p}-noora",{{y:300,opacity:0}},{{y:0,opacity:1,duration:1.0,ease:"expo.out"}},C[2]-0.6);
tl.to("#{p}-cam",{{scale:1.0,y:0,duration:1.0,ease:"power2.inOut"}},C[2]-0.6);
const hitT=C[2]+0.9;
tl.fromTo("#{p}-hit",{{opacity:0.9,attr:{{r:60}}}},{{opacity:0,attr:{{r:260}},duration:0.9,ease:"expo.out",immediateRender:false}},hitT);
tl.fromTo("#{p}-noora",{{scale:0.97}},{{scale:1,duration:0.3,ease:"expo.out",transformOrigin:"50% 100%"}},hitT);
'''
    return "", html, js


# 7 ---------------------------------------------------------------- signs
def signs(p):
    T = THEN
    food = []
    for k, x in enumerate(range(160, 1800, 260)):
        food.append(f'<ellipse cx="{x}" cy="640" rx="110" ry="26" fill="#C9A86A" stroke="#8A6A3A" stroke-width="5"/>')
        if k % 3 == 0:
            food.append(f'<path d="M{x - 80} 630 C{x - 60} 560 {x + 60} 560 {x + 80} 630 Z" fill="#E8DCC0"/>')
        elif k % 3 == 1:
            food.append("".join(f'<ellipse cx="{x - 50 + j * 25}" cy="{615 - (j % 2) * 14}" rx="14" ry="20" fill="#5B2A1A"/>' for j in range(5)))
        else:
            food.append(f'<circle cx="{x - 30}" cy="610" r="26" fill="{RED}"/><circle cx="{x + 20}" cy="604" r="30" fill="#C9862E"/><circle cx="{x + 4}" cy="580" r="22" fill="#7D8A3A"/>')
    dancers = "".join(woman(160 + k * 230, 600, 300 + (k % 3) * 20, ["#2D3A6B", "#5B2A4A", "#1F4A48", "#6B4A1F"][k % 4],
                            f'{p}-d{k}', trim=T["gold"]) for k in range(8))
    faces = []
    for k, x in enumerate([60, 560, 1060, 1560]):
        flip = k % 2 == 1
        tr = f'translate({x + (380 if flip else 0)},180) scale({-1 if flip else 1},1) scale(0.95)'
        faces.append(f'<g transform="{tr}"><path d="{PROFILE}" fill="#060B16"/>'
                     f'<path id="{p}-eye{k}" d="M298 172 C312 160 332 162 342 174 C330 184 312 186 298 172 Z" fill="{T["lamp"]}" opacity="0"/></g>')
    inner = (f'<g id="{p}-shotA"><rect width="1920" height="1080" fill="{T["wall"]}"/>'
             f'<g id="{p}-dancers">{dancers}</g>'
             f'<rect x="0" y="600" width="1920" height="80" fill="#4A3424"/>'
             f'<g id="{p}-food">{"".join(food)}</g>'
             f'<rect x="0" y="680" width="1920" height="400" fill="#2E2016"/></g>'
             f'<g id="{p}-shotB" opacity="0"><rect width="1920" height="1080" fill="{T["deep"]}"/>'
             f'<rect x="0" y="0" width="1920" height="1080" fill="{T["wall"]}" opacity="0.5"/>' + "".join(faces) + '</g>')
    html = f'<div id="{p}-cam" class="cam">' + svg(p, inner) + '</div>'
    js = f'''
// shot A: a feast no one touches, the guests dance on and on
tl.fromTo("#{p}-cam",{{scale:1.3,x:500}},{{scale:1.3,x:-500,duration:C[2]-0.2,ease:"power1.inOut",transformOrigin:"50% 60%"}},0);
for(let k=0;k<8;k++){{
  for(let t=k*0.09;t<C[2];t+=0.8){{
    tl.to("#{p}-d"+k,{{rotation:(k%2?4:-4)*(1+(k%3)*0.2),duration:0.4,ease:"sine.inOut",transformOrigin:"50% 100%"}},t);
    tl.to("#{p}-d"+k,{{rotation:0,duration:0.4,ease:"sine.inOut",transformOrigin:"50% 100%"}},t+0.4);
  }}
}}
// shot B: hard cut to faces; their eyes catch the light one by one
tl.set("#{p}-shotB",{{opacity:1}},C[2]-0.2);
tl.set("#{p}-cam",{{scale:1.05,x:0}},C[2]-0.2);
[0,2,1,3].forEach((k,i)=>tl.fromTo("#{p}-eye"+k,{{opacity:0}},{{opacity:1,duration:0.12}},C[2]+0.5+i*0.45));
tl.to("#{p}-cam",{{scale:1.6,x:-560*0.6+300,y:250,duration:D-C[2]-0.6,ease:"power2.in",transformOrigin:"50% 50%"}},C[2]+0.6);
'''
    return "", html, js


# 8 ---------------------------------------------------------------- hooves
def hooves(p):
    T = THEN
    hems = []
    cols = ["#2D3A6B", "#5B2A4A", "#1F4A48", "#6B4A1F"]
    for k, x in enumerate([-60, 420, 1500]):
        hems.append(f'<g transform="translate({x},0)"><g id="{p}-hem{k}">'
                    f'<path d="M60 0 L420 0 C440 300 470 560 500 760 L0 760 C30 560 40 300 60 0 Z" fill="{cols[k]}"/>'
                    f'<path d="M0 740 C160 770 340 770 500 740" fill="none" stroke="{T["gold"]}" stroke-width="12"/></g></g>')
    leg = ('<path d="M10 0 L92 0 C104 70 100 120 70 160 L60 172 C64 200 72 240 78 280 L40 280 C34 240 28 200 24 170 C18 120 6 60 10 0 Z" fill="#5A3A24"/>'
           '<path d="M92 8 L108 24 L95 32 L110 50 L97 58 L108 78 L95 88 L102 110 L88 122 L92 146" fill="none" stroke="#2A1A10" stroke-width="7" stroke-linejoin="round"/>'
           '<path d="M24 40 L40 52 M30 80 L48 92 M34 200 L50 210 M44 240 L60 250" stroke="#2A1A10" stroke-width="5"/>'
           f'<path d="M30 280 L88 280 L100 322 L66 322 L59 298 L52 322 L18 322 Z" fill="{RED}" stroke="#1A0E0A" stroke-width="6" stroke-linejoin="round"/>')
    focus = (f'<g transform="translate(960,0)"><g id="{p}-skirt">'
             f'<path d="M-260 0 L260 0 C280 260 300 520 320 720 L-320 720 C-300 520 -280 260 -260 0 Z" fill="#3A2D5B"/>'
             f'<path d="M-320 700 C-100 730 100 730 320 700" fill="none" stroke="{T["gold"]}" stroke-width="12"/></g></g>'
             f'<g id="{p}-legs" transform="translate(790,440) scale(1.38)"><g>{leg}</g><g transform="translate(150,6)">{leg}</g></g>')
    eyeshot = (f'<g id="{p}-shotA"><rect width="1920" height="1080" fill="{T["wall"]}"/>'
               f'<g transform="translate(560,40) scale(2.1)"><path d="{PROFILE}" fill="#060B16"/>'
               f'<path d="M298 172 C312 160 332 162 342 174 C330 184 312 186 298 172 Z" fill="{T["cream"]}"/>'
               f'<g id="{p}-pupilwrap"><circle id="{p}-pupil" cx="330" cy="172" r="7" fill="#060B16"/></g></g></g>')
    floor = (f'<g id="{p}-shotB" opacity="0"><rect width="1920" height="1080" fill="#16213A"/>'
             f'<rect x="0" y="880" width="1920" height="200" fill="#7E2621"/>'
             f'<g fill="none" stroke="{T["gold"]}" stroke-width="5">' +
             "".join(f'<path d="M{x} 920 L{x + 40} 960 L{x} 1000 L{x - 40} 960 Z"/>' for x in range(60, 1920, 140)) + '</g>'
             f'<g id="{p}-crowd">' + "".join(hems) + '</g>' + focus + '</g>')
    html = (f'<div id="{p}-cam" class="cam">' + svg(p, eyeshot + floor) + '</div>'
            f'<div id="{p}-flash"></div>')
    css = f'#{p}-flash{{position:absolute;inset:0;background:{RED};opacity:0;mix-blend-mode:multiply}}'
    js = f'''
// shot A: a band member's eye drifts down
tl.fromTo("#{p}-cam",{{scale:1.0}},{{scale:1.12,duration:C[1]-0.1,ease:"power1.inOut",transformOrigin:"60% 30%"}},0);
tl.fromTo("#{p}-pupil",{{attr:{{cy:172,cx:330}}}},{{attr:{{cy:178,cx:334}},duration:0.6,ease:"power2.inOut"}},C[0]+1.0);
// shot B: cut down to the hems on the carpet
tl.set("#{p}-shotB",{{opacity:1}},C[1]-0.1);
tl.set("#{p}-cam",{{scale:1.0}},C[1]-0.1);
for(let k=0;k<3;k++) for(let t=C[1]+k*0.15;t<C[2];t+=0.7){{
  tl.to("#{p}-hem"+k,{{skewX:(k%2?5:-5),duration:0.35,ease:"sine.inOut",transformOrigin:"50% 0%"}},t);
  tl.to("#{p}-hem"+k,{{skewX:0,duration:0.35,ease:"sine.inOut",transformOrigin:"50% 0%"}},t+0.35);
}}
tl.set("#{p}-legs",{{opacity:0}},0);
// the hem swings up: hooves
tl.set("#{p}-legs",{{opacity:1}},C[2]-0.9);
tl.fromTo("#{p}-skirt",{{y:0,skewX:0}},{{y:-260,skewX:-8,duration:0.5,ease:"power3.out",transformOrigin:"50% 0%"}},C[2]-0.9);
tl.fromTo("#{p}-flash",{{opacity:0.45}},{{opacity:0,duration:0.8,ease:"power2.out"}},C[2]-0.4);
// freeze, and push in slowly
tl.fromTo("#{p}-cam",{{scale:1.0}},{{scale:1.5,duration:D-C[2]+0.4,ease:"power1.out",transformOrigin:"50% 70%",immediateRender:false}},C[2]-0.4);
'''
    return css, html, js


# 9 ---------------------------------------------------------------- whisper
def whisper(p):
    T = THEN
    inner = (f'<g id="{p}-shotA"><rect width="1920" height="1080" fill="{T["wall"]}"/>'
             f'<g transform="translate(1660,120) scale(-1.9,1.9)"><g id="{p}-noora"><path d="{PROFILE}" fill="#060B16"/>'
             f'<path d="M300 178 C312 174 330 176 342 182" fill="none" stroke="{T["cream"]}" stroke-width="4"/></g></g>'
             f'<g transform="translate(60,170) scale(1.75)"><g id="{p}-woman"><path d="{PROFILE}" fill="#0E1730"/>'
             f'<path d="M298 172 C312 160 332 162 342 174 C330 184 312 186 298 172 Z" fill="{T["cream"]}"/>'
             f'<circle cx="326" cy="172" r="7" fill="#060B16"/></g></g>'
             f'<g id="{p}-breath" fill="none" stroke="{T["cream"]}" stroke-width="4" opacity="0">'
             f'<path d="M760 600 C800 580 840 600 880 580"/><path d="M770 630 C810 610 850 630 890 610"/></g></g>'
             f'<g id="{p}-shotB" opacity="0"><rect width="1920" height="1080" fill="{T["wall"]}"/>'
             f'<g fill="#16213A">' + "".join(woman(140 + k * 240, 760, 300, "#16213A", f'{p}-gg{k}') for k in range(8)) + '</g>'
             f'<rect x="0" y="760" width="1920" height="320" fill="#16213A"/>'
             + "".join(woman(380 + k * 290, 1080, 420, "#060B16", f'{p}-bb{k}', drum=(k % 2 == 0)) for k in range(5)) + '</g>')
    html = (f'<div id="{p}-cam" class="cam">' + svg(p, inner) + '</div>'
            f'<div id="{p}-quote" class="label"><div class="ml">“നിർത്തരുത്.”</div></div>')
    css = f'''#{p}-quote{{position:absolute;left:0;right:0;top:120px;text-align:center}}
#{p}-quote .ml{{font-family:{ML};font-weight:700;font-size:130px;line-height:1.3;color:{T["lamp"]};text-shadow:6px 8px 0 rgba(0,0,0,.5)}}'''
    js = f'''
tl.fromTo("#{p}-woman",{{x:-60}},{{x:40,duration:C[1],ease:"power2.inOut"}},0);
tl.fromTo("#{p}-breath",{{opacity:0,x:-20}},{{opacity:0.8,x:20,duration:0.8,ease:"power2.out"}},C[0]+0.6);
tl.to("#{p}-breath",{{opacity:0,duration:0.4}},C[0]+1.6);
tl.fromTo("#{p}-cam",{{scale:1.0}},{{scale:1.1,duration:C[2],ease:"power1.inOut",transformOrigin:"70% 40%"}},0);
tl.fromTo("#{p}-quote",{{opacity:0,clipPath:"inset(0 100% 0 0)"}},{{opacity:1,clipPath:"inset(0 0% 0 0)",duration:0.8,ease:"power2.out"}},C[1]+1.4);
tl.to("#{p}-quote",{{opacity:0,duration:0.3,ease:"power3.in"}},C[2]-0.3);
// cut wide: heads down, they keep playing
tl.set("#{p}-shotB",{{opacity:1}},C[2]);
tl.set("#{p}-cam",{{scale:1.0}},C[2]);
tl.to("#{p}-cam",{{scale:1.08,duration:D-C[2],ease:"power1.inOut",transformOrigin:"50% 80%"}},C[2]);
for(let k=0;k<5;k++) for(let t=C[2]+k*0.07;t<D;t+=0.5)
  tl.fromTo("#{p}-bb"+k,{{scale:0.985}},{{scale:1,duration:0.25,ease:"expo.out",transformOrigin:"50% 100%"}},t);
for(let k=0;k<8;k++) for(let t=C[2]+k*0.11;t<D;t+=0.9){{
  tl.to("#{p}-gg"+k,{{rotation:(k%2?4:-4),duration:0.45,ease:"sine.inOut",transformOrigin:"50% 100%"}},t);
  tl.to("#{p}-gg"+k,{{rotation:0,duration:0.45,ease:"sine.inOut",transformOrigin:"50% 100%"}},t+0.45);
}}
'''
    return css, html, js


# 10 --------------------------------------------------------------- adhan
def adhan(p):
    T = THEN
    clips, r, g = hall(p, "gold")
    sky = (f'<g id="{p}-shotA"><rect id="{p}-sky" width="1920" height="1080" fill="#0A1222"/>'
           f'<ellipse id="{p}-dawn" cx="960" cy="1000" rx="1300" ry="420" fill="#C9805A" opacity="0"/>'
           f'<path d="M0 900 L1920 900 L1920 1080 L0 1080 Z" fill="#05080F"/>'
           f'<g id="{p}-minaret" fill="#05080F"><rect x="1100" y="420" width="70" height="500"/>'
           f'<path d="M1080 420 L1190 420 L1170 380 L1100 380 Z"/><path d="M1105 380 C1105 320 1165 320 1165 380 Z"/>'
           f'<rect x="1132" y="270" width="6" height="60"/><rect x="1070" y="560" width="130" height="20"/>'
           f'<path d="M700 900 L700 700 C700 610 900 610 900 700 L900 900 Z"/></g>'
           + "".join(f'<path id="{p}-w{k}" d="M{1135 - 80 - k * 90} {330 + k * 10} C{1135 - 80 - k * 90} {250 - k * 40} {1135 + 80 + k * 90} {250 - k * 40} {1135 + 80 + k * 90} {330 + k * 10}" '
                     f'fill="none" stroke="{T["cream"]}" stroke-width="4" opacity="0"/>' for k in range(3)) +
           f'<path id="{p}-win" d="{arch_path(960, -200, 1500, 1500)}" fill="none" stroke="{T["deep"]}" stroke-width="260"/>'
           '</g>')
    inner = f'<g id="{p}-shotB" opacity="0"><g>{r}</g><g>{g}</g></g>' + sky
    html = f'<div id="{p}-cam" class="cam">' + svg(p, inner, clips) + f'</div><div id="{p}-dark"></div>'
    css = f'#{p}-dark{{position:absolute;inset:0;background:#02040A;opacity:0}}'
    js = f'''
// shot A: through the window, the sky begins to pale; the call rises from the minaret
tl.fromTo("#{p}-cam",{{scale:1.0}},{{scale:1.08,duration:C[1]-0.2,ease:"power1.inOut",transformOrigin:"58% 40%"}},0);
tl.fromTo("#{p}-sky",{{fill:"#0A1222"}},{{fill:"#3A4C6E",duration:C[1],ease:"power1.in"}},0);
tl.fromTo("#{p}-dawn",{{opacity:0}},{{opacity:0.55,duration:C[1],ease:"power1.in"}},0);
for(let k=0;k<3;k++) for(let rep=0;rep<3;rep++){{
  const t=C[0]+1.4+rep*1.2+k*0.3;
  if(t<C[1]-0.3){{
    tl.fromTo("#{p}-w"+k,{{opacity:0}},{{opacity:0.8,duration:0.3}},t);
    tl.to("#{p}-w"+k,{{opacity:0,duration:0.6}},t+0.3);
  }}
}}
// shot B: back inside; the music stops, the lights go out
tl.set("#{p}-shotB",{{opacity:1}},C[1]-0.2);
tl.set("#{p}-shotA",{{opacity:0}},C[1]-0.2);
tl.set("#{p}-cam",{{scale:1.15}},C[1]-0.2);
tl.to("#{p}-dark",{{opacity:0.55,duration:0.08}},C[1]+1.5);
tl.to("#{p}-lanterns",{{opacity:0.15,duration:0.08}},C[1]+1.5);
tl.to("#{p}-pools",{{opacity:0,duration:0.08}},C[1]+1.5);
tl.to("#{p}-cam",{{scale:1.24,duration:Math.max(0.5,C[2]+0.3-(C[1]+1.6)),ease:"power1.inOut",transformOrigin:"50% 60%"}},C[1]+1.6);
// the guests and bride vanish, one by one, then all
const vs=C[2]+0.4;
[4,1,6,2,7,0,5,3].forEach((k,i)=>tl.to("#{p}-g"+k,{{opacity:0,scaleY:0.2,y:60,duration:0.45,ease:"power3.in",transformOrigin:"50% 100%"}},vs+i*0.22));
tl.to("#{p}-bride",{{opacity:0,y:40,duration:0.6,ease:"power3.in"}},vs+1.9);
tl.to("#{p}-dark",{{opacity:0,duration:0.8}},vs+2.4);
// and the hall falls back into ruin
tl.set("#{p}-ruin",{{opacity:1}},vs+2.4);
tl.fromTo("#{p}-gold",{{clipPath:"circle(110% at 50% 62%)"}},{{clipPath:"circle(0% at 50% 62%)",duration:1.2,ease:"power3.in"}},vs+2.4);
tl.to("#{p}-cam",{{scale:1.0,duration:1.4,ease:"power2.inOut"}},vs+2.4);
tl.to("#{p}-cam",{{scale:1.07,duration:Math.max(0.5,D-(vs+3.9)),ease:"power1.inOut",transformOrigin:"50% 70%"}},vs+3.9);
'''
    return css, html, js


# 11 --------------------------------------------------------------- dawn
def dawn(p):
    inner = (f'<radialGradient id="{p}-sky" cx="70%" cy="90%" r="90%"><stop offset="0" stop-color="#F2D8A8"/>'
             f'<stop offset="1" stop-color="#C9B79C"/></radialGradient>'
             f'<rect width="1920" height="1080" fill="url(#{p}-sky)"/>'
             f'<circle id="{p}-sun" cx="1500" cy="760" r="90" fill="#F7E3B5"/>'
             f'<g transform="translate(1050,800) scale(1.05)">{mansion(f"{p}-house", lit=False, ruined=True)}</g>'
             f'<path d="M0 780 C400 760 800 820 1920 790 L1920 1080 L0 1080 Z" fill="#C9A878"/>'
             f'<path d="M0 900 C500 870 1100 940 1920 900 L1920 1080 L0 1080 Z" fill="#B8956A"/>'
             f'<g id="{p}-band">' + "".join(woman(160 + k * 70, 940 + (k % 2) * 10, 200, "#3B2E22", f'{p}-b{k}', drum=(k == 2)) for k in range(5)) + '</g>')
    html = f'<div id="{p}-cam" class="cam">' + svg(p, inner) + '</div>'
    js = f'''
tl.fromTo("#{p}-cam",{{scale:1.35,x:-260,y:120}},{{scale:1.0,x:0,y:0,duration:D,ease:"power2.inOut",transformOrigin:"50% 60%"}},0);
tl.fromTo("#{p}-sun",{{y:120}},{{y:-40,duration:D,ease:"none"}},0);
// at the last line, the band turns away
for(let k=0;k<5;k++) tl.to("#{p}-b"+k,{{x:-60-k*20,duration:2.2,ease:"power1.in"}},C[2]+0.6+k*0.1);
'''
    return "", html, js


# 12 --------------------------------------------------------------- after
def after(p):
    T = THEN
    shotA = (f'<g id="{p}-shotA"><rect width="1920" height="1080" fill="#1C2740"/>'
             f'<rect x="0" y="760" width="1920" height="320" fill="#2E2016"/>'
             f'<path id="{p}-light" d="M800 0 L1120 0 L1360 1080 L560 1080 Z" fill="{T["lamp"]}" opacity="0.2"/>'
             f'<g transform="translate(960,830)"><g id="{p}-drum"><ellipse cx="0" cy="0" rx="260" ry="70" fill="#E9D7AE" stroke="#8A6A3A" stroke-width="14"/>'
             f'<ellipse cx="0" cy="0" rx="200" ry="52" fill="none" stroke="#C9A86A" stroke-width="3"/>'
             f'<g fill="{T["gold"]}"><circle cx="-250" cy="10" r="10"/><circle cx="250" cy="10" r="10"/><circle cx="0" cy="68" r="10"/></g></g></g></g>')
    pilgrims = "".join(woman(80 + (k % 12) * 160 + (k // 12) * 70, 640 + (k // 12) * 150, 170 + (k // 12) * 70, "#F3EEE3", f'{p}-pg{k}')
                       for k in range(36))
    shotB = (f'<g id="{p}-shotB" opacity="0"><rect width="1920" height="1080" fill="#E9D2A6"/>'
             f'<circle cx="960" cy="420" r="160" fill="#F7E7C2"/>'
             f'<rect x="0" y="560" width="1920" height="520" fill="#D9BC8A"/><g id="{p}-pilg">{pilgrims}</g></g>')
    stage = "".join(woman(560 + k * 200, 900, 360, "#060B16", f'{p}-s{k}', drum=(k % 2 == 0)) for k in range(5))
    shotC = (f'<g id="{p}-shotC" opacity="0"><rect width="1920" height="1080" fill="{T["wall"]}"/>'
             f'<path d="{arch_path(960, 90, 700, 900)}" fill="{T["deep"]}"/>'
             f'<rect x="0" y="780" width="1920" height="300" fill="#16213A"/>{stage}</g>')
    html = f'<div id="{p}-cam" class="cam">' + svg(p, shotA + shotB + shotC) + '</div>'
    js = f'''
// shot A: the drum is laid down; the light goes out
tl.fromTo("#{p}-drum",{{y:-420,rotation:-8}},{{y:0,rotation:0,duration:1.4,ease:"power3.out",transformOrigin:"50% 50%"}},0.2);
tl.fromTo("#{p}-cam",{{scale:1.0}},{{scale:1.12,duration:C[1],ease:"power1.inOut"}},0);
tl.to("#{p}-light",{{opacity:0,duration:0.6,ease:"power2.in"}},C[1]-1.2);
// shot B: pilgrims in white
tl.set("#{p}-shotB",{{opacity:1}},C[1]+1.2);
tl.set("#{p}-cam",{{scale:1.0}},C[1]+1.2);
tl.fromTo("#{p}-pilg",{{x:0}},{{x:-120,duration:C[2]-C[1],ease:"none"}},C[1]+1.2);
// shot C: the band walks off, each a different way
tl.set("#{p}-shotC",{{opacity:1}},C[2]);
const dirs=[-1200,-800,0,900,1300];
for(let k=0;k<5;k++){{
  if(k===2) tl.to("#{p}-s2",{{y:-60,scale:0.6,opacity:0,duration:2.4,ease:"power2.in",transformOrigin:"50% 100%"}},C[2]+0.8);
  else tl.to("#{p}-s"+k,{{x:dirs[k],duration:2.6,ease:"power2.in"}},C[2]+0.6+Math.abs(k-2)*0.2);
}}
'''
    return "", html, js


# 13 --------------------------------------------------------------- legend
def legend(p):
    T = THEN
    inner = (f'<radialGradient id="{p}-sky" cx="50%" cy="100%" r="90%"><stop offset="0" stop-color="#1D2B48"/>'
             f'<stop offset="1" stop-color="#070C18"/></radialGradient>'
             f'<rect width="1920" height="1080" fill="url(#{p}-sky)"/>'
             f'<g transform="translate(1380,200)"><path d="M0 -50 A50 50 0 1 0 0 50 A38 38 0 1 1 0 -50 Z" fill="{T["cream"]}" transform="rotate(25)"/></g>'
             f'<g transform="translate(960,860) scale(0.95)">{mansion(f"{p}-house", lit=False, ruined=True)}</g>'
             f'<rect x="0" y="0" width="1920" height="1080" fill="#0A1222" opacity="0.55"/>'
             f'<rect id="{p}-glint" x="{960 + 110 * 0.95 - 26:.0f}" y="{860 - 330 * 0.95:.0f}" width="50" height="67" fill="{T["lamp"]}" opacity="0"/>'
             f'<path d="M0 840 C600 820 1300 880 1920 840 L1920 1080 L0 1080 Z" fill="#0B1220"/>')
    html = (f'<div id="{p}-cam" class="cam">' + svg(p, inner) + '</div>'
            f'<div id="{p}-end"><div class="ml">ജിന്നുകളുടെ കല്യാണം</div><div class="rule"></div>'
            f'<div class="en">The Jinn Wedding · a Gulf legend</div></div>')
    css = f'''#{p}-house path{{}}
#{p}-end{{position:absolute;inset:0;background:#05080F;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0}}
#{p}-end .ml{{font-family:{ML};font-weight:700;font-size:140px;line-height:1.3;color:{T["cream"]}}}
#{p}-end .rule{{width:480px;height:8px;margin:18px 0 24px;background:{RED}}}
#{p}-end .en{{font-family:{EN};font-weight:600;font-size:56px;letter-spacing:.08em;color:{T["lamp"]}}}'''
    js = f'''
// the ruined house at night, the house is darker than the sky
tl.set("#{p}-house",{{opacity:0.9}},0);
tl.fromTo("#{p}-cam",{{scale:1.0}},{{scale:1.3,duration:E[2],ease:"power1.inOut",transformOrigin:"55% 55%"}},0);
// one window lights for a moment as the drum is heard
tl.to("#{p}-glint",{{opacity:1,duration:0.1}},C[2]+2.0);
tl.to("#{p}-glint",{{opacity:0,duration:0.1}},C[2]+2.6);
tl.to("#{p}-glint",{{opacity:1,duration:0.08}},C[2]+2.9);
tl.to("#{p}-glint",{{opacity:0,duration:0.5}},C[2]+3.1);
// end card
const t0=E[2]+0.6;
tl.to("#{p}-end",{{opacity:1,duration:0.5,ease:"power2.inOut"}},t0);
tl.fromTo("#{p}-end .ml",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.2,ease:"power2.out"}},t0+0.3);
tl.fromTo("#{p}-end .rule",{{scaleX:0}},{{scaleX:1,duration:0.7,ease:"expo.out"}},t0+1.1);
tl.fromTo("#{p}-end .en",{{opacity:0}},{{opacity:1,duration:0.6}},t0+1.4);
'''
    return css, html, js


SCENES = dict(ruin=ruin, kuwait=kuwait, noora=noora, call=call, drive=drive, wedding=wedding, signs=signs,
              hooves=hooves, whisper=whisper, adhan=adhan, dawn=dawn, after=after, legend=legend)
