"""Thumbnail 1280x720: the bride with glowing eyes and hooves, big Malayalam title."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import WOMAN, BRIDE_VEIL, arch_path, lattice
F = "file:///home/user/jinn-wedding/assets/fonts/"
leg = ('<path d="M10 0 L92 0 C104 70 100 120 70 160 L60 172 C64 200 72 240 78 280 L40 280 C34 240 28 200 24 170 C18 120 6 60 10 0 Z" fill="#6A4630"/>'
       '<path d="M92 8 L108 24 L95 32 L110 50 L97 58 L108 78 L95 88 L102 110 L88 122 L92 146" fill="none" stroke="#2A1A10" stroke-width="7"/>'
       '<path d="M30 280 L88 280 L100 322 L66 322 L59 298 L52 322 L18 322 Z" fill="#C8352C" stroke="#1A0E0A" stroke-width="7"/>')
s = 1.62
bx = 330
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'NSM';font-weight:700;src:url('{F}noto-serif-malayalam-malayalam-700-normal.woff2')}}
@font-face{{font-family:'NSans';font-weight:700;src:url('{F}noto-sans-malayalam-malayalam-700-normal.woff2')}}
@font-face{{font-family:'NSansL';font-weight:700;src:url('{F}noto-sans-malayalam-latin-700-normal.woff2')}}
html,body{{margin:0;width:1280px;height:720px;overflow:hidden;background:#0A1222}}
svg{{position:absolute;left:0;top:0}}
.t{{position:absolute;right:46px;text-align:right;font-family:'NSM';font-weight:700;color:#F6D58E;
   text-shadow:0 0 2px #000,6px 7px 0 #000,-2px -2px 0 #000,2px -2px 0 #000,-2px 2px 0 #000}}
#l1{{top:120px;font-size:112px;line-height:1.2}}
#l2{{top:262px;font-size:150px;line-height:1.2;color:#FFFFFF}}
#tag{{position:absolute;right:52px;top:520px;background:#C8352C;color:#fff;font-family:'NSans','NSansL';font-weight:700;
   font-size:58px;padding:6px 30px 12px;border-radius:10px;box-shadow:6px 7px 0 #000;transform:rotate(-3deg)}}
#en{{position:absolute;right:56px;top:54px;font-family:'NSansL';font-weight:700;font-size:34px;letter-spacing:.18em;color:#E3AE4E;
   text-shadow:3px 3px 0 #000}}
</style></head><body>
<svg width="1280" height="720" viewBox="0 0 1280 720" xmlns="http://www.w3.org/2000/svg">
<defs><radialGradient id="g" cx="30%" cy="45%" r="75%"><stop offset="0" stop-color="#2B3A60"/><stop offset="1" stop-color="#070C18"/></radialGradient>
<radialGradient id="v" cx="50%" cy="50%" r="75%"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.7"/></radialGradient>
<clipPath id="a-clip"><path d="{arch_path(bx, 20, 520, 760)}"/></clipPath></defs>
<rect width="1280" height="720" fill="url(#g)"/>
<path d="{arch_path(bx, 20, 520, 760)}" fill="#0E1730"/>
{lattice(bx-260, 20, 520, 760, "#E3AE4E", 4, "a", 0.45)}
<path d="{arch_path(bx, 20, 520, 760)}" fill="none" stroke="#E3AE4E" stroke-width="10"/>
<rect x="0" y="640" width="1280" height="80" fill="#5E1C18"/>
<path d="M0 646 L1280 646" stroke="#E3AE4E" stroke-width="5"/>
<g transform="translate({bx - 50*s:.1f},40) scale({s})">
  <path d="{BRIDE_VEIL}" fill="#F3E6CC" opacity="0.5" transform="translate(0,0) scale(1,0.93)"/>
  <path d="{WOMAN}" fill="#EDE2CB" transform="scale(1,0.93)"/>
  <ellipse cx="50" cy="40" rx="15" ry="18" fill="#0A1222"/>
  <path d="M38 38 C41 34 46 34 48 38 C46 41 41 41 38 38 Z" fill="#FFE27A"/>
  <path d="M52 38 C54 34 59 34 62 38 C59 41 54 41 52 38 Z" fill="#FFE27A"/>
  <path d="M8 262 C40 268 60 268 92 262" fill="none" stroke="#E3AE4E" stroke-width="5" transform="scale(1,0.93)"/>
</g>
<g transform="translate({bx-62},458) scale(0.6)">{leg}</g>
<g transform="translate({bx+6},462) scale(0.6)">{leg}</g>
<rect width="1280" height="720" fill="url(#v)"/>
</svg>
<div id="en">THE JINN WEDDING</div>
<div class="t" id="l1">ജിന്നുകളുടെ</div>
<div class="t" id="l2">കല്യാണം</div>
<div id="tag">സത്യകഥയോ?</div>
</body></html>'''
open("/home/user/jinn-wedding/build/thumbnail.html", "w").write(html)
