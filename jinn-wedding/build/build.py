"""Generate index.html, compositions/*.html and compositions/captions.html from script.json.
Line timings come from the voice files in assets/voice/ when they exist, else from an estimate.
Run:  python3 build/build.py"""
import json, os, subprocess, sys, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "build"))
from scenes import SCENES  # noqa: E402

GAP = 0.35
script = json.load(open(os.path.join(ROOT, "script.json")))

FONTS = """
@font-face{font-family:'Noto Serif Malayalam';font-weight:700;src:url('assets/fonts/noto-serif-malayalam-malayalam-700-normal.woff2') format('woff2')}
@font-face{font-family:'Noto Serif Malayalam';font-weight:500;src:url('assets/fonts/noto-serif-malayalam-malayalam-500-normal.woff2') format('woff2')}
@font-face{font-family:'Cormorant Garamond';font-weight:600;src:url('assets/fonts/cormorant-garamond-latin-600-normal.woff2') format('woff2')}
@font-face{font-family:'Noto Sans Malayalam';font-weight:500;src:url('assets/fonts/noto-sans-malayalam-latin-500-normal.woff2') format('woff2')}
@font-face{font-family:'Noto Sans Malayalam';font-weight:700;src:url('assets/fonts/noto-sans-malayalam-latin-700-normal.woff2') format('woff2')}
"""


def audio_len(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return float(out)


def voice_file(sid, i):
    for ext in ("mp3", "wav", "m4a"):
        f = f"assets/voice/{sid}_{i + 1}.{ext}"
        if os.path.exists(os.path.join(ROOT, f)):
            return f
    return None


def r3(x):
    return round(x, 3)


timeline = []  # per scene: dict(id, start, dur, C, E, lines=[(start_abs, end_abs, ml, en, file)])
t = 0.0
for sc in script["scenes"]:
    sid = sc["id"]
    local = sc["lead"]
    C, E, lines = [], [], []
    for i, (ml, en) in enumerate(sc["lines"]):
        f = voice_file(sid, i)
        d = audio_len(os.path.join(ROOT, f)) if f else len(ml) / 12.5 + 0.2
        C.append(r3(local)); E.append(r3(local + d))
        lines.append((r3(t + local), r3(t + local + d), ml, en, f))
        local += d + GAP
    dur = r3(local - GAP + sc["tail"])
    timeline.append(dict(id=sid, start=r3(t), dur=dur, C=C, E=E, lines=lines))
    t += dur
TOTAL = r3(t)

# ---------------------------------------------------------------- scenes
BASE_CSS = """#root{position:absolute;inset:0;overflow:hidden;background:#0A1222}
.cam{position:absolute;left:0;top:0;width:1920px;height:1080px}
.cam svg{position:absolute;left:0;top:0;width:1920px;height:1080px;display:block}
"""
os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)
for sc in timeline:
    p = sc["id"]
    css, body, js = SCENES[p](p)
    doc = f"""<template>
<style>{FONTS}{BASE_CSS}{css}</style>
<div id="root" data-composition-id="{p}" data-width="1920" data-height="1080" data-duration="{sc['dur']}"
  data-layout-allow-overflow data-layout-allow-overlap>
{body}
</div>
<script>
(function(){{
const D={sc['dur']}, C={json.dumps(sc['C'])}, E={json.dumps(sc['E'])};
const tl=gsap.timeline({{paused:true}});
{js}
tl.set({{}},{{}},D);
window.__timelines["{p}"]=tl;
}})();
</script>
</template>
"""
    open(os.path.join(ROOT, "compositions", f"{p}.html"), "w").write(doc)

# ---------------------------------------------------------------- captions
groups = []
k = 0
for sc in timeline:
    for (s, e, ml, en, f) in sc["lines"]:
        groups.append(f'<div id="cap{k}" class="clip cap" data-start="{r3(s - 0.05)}" data-duration="{r3(e - s + 0.25)}" '
                      f'data-track-index="0"><span id="cap{k}-t" class="t">{H.escape(en)}</span></div>')
        k += 1
cap_js = "\n".join(
    f'tl.fromTo("#cap{i}-t",{{opacity:0}},{{opacity:1,duration:0.15,ease:"power2.out"}},{r3(float(g.split("data-start=")[1].split(chr(34))[1]))});'
    for i, g in enumerate(groups))
captions = f"""<template>
<style>{FONTS}
#root{{position:absolute;inset:0}}
.cap{{position:absolute;left:0;right:0;bottom:84px;text-align:center;overflow:visible}}
.cap .t{{display:inline-block;max-width:1500px;padding:10px 26px 12px;font-family:'Noto Sans Malayalam',sans-serif;
  font-weight:500;font-size:42px;line-height:1.3;color:#F3E6CC;background:rgba(8,10,16,.55);border-radius:6px}}
</style>
<div id="root" data-composition-id="captions" data-width="1920" data-height="1080" data-duration="{TOTAL}">
{chr(10).join(groups)}
</div>
<script>
(function(){{
const tl=gsap.timeline({{paused:true}});
{cap_js}
tl.set({{}},{{}},{TOTAL});
window.__timelines["captions"]=tl;
}})();
</script>
</template>
"""
open(os.path.join(ROOT, "compositions", "captions.html"), "w").write(captions)

# ---------------------------------------------------------------- root
hosts = "\n".join(
    f'      <div id="{sc["id"]}" data-composition-id="{sc["id"]}" data-composition-src="compositions/{sc["id"]}.html" '
    f'data-start="{sc["start"]}" data-duration="{sc["dur"]}" data-track-index="1" data-track-kind="graphics" '
    f'data-width="1920" data-height="1080"></div>' for sc in timeline)
voices = []
k = 0
for sc in timeline:
    for (s, e, ml, en, f) in sc["lines"]:
        if f:
            voices.append(f'      <audio id="vo{k}" class="clip" src="{f}" data-start="{s}" data-duration="{r3(e - s)}" '
                          f'data-track-index="4" data-volume="1"></audio>')
        k += 1
extra_audio = ""
audio_cfg = os.path.join(ROOT, "build", "audio.json")


def pos(spec):
    sc = next(x for x in timeline if x["id"] == spec["scene"])
    base = sc["start"]
    if spec.get("line") is not None:
        base += (sc["E"] if spec.get("edge") == "end" else sc["C"])[spec["line"]]
    elif spec.get("edge") == "end":
        base += sc["dur"]
    return r3(base + spec.get("at", 0))


if os.path.exists(audio_cfg):
    for a in json.load(open(audio_cfg)):
        start = pos(a["from"])
        attrs = f'data-start="{start}" data-volume="{a.get("volume", 1)}" data-track-index="{a.get("track", 6)}"'
        if a.get("to"):
            attrs += f' data-duration="{r3(pos(a["to"]) - start)}"'
        elif a.get("duration"):
            attrs += f' data-duration="{a["duration"]}"'
        for k in ("fade_in", "fade_out", "media_start"):
            if a.get(k):
                attrs += f' data-{k.replace("_", "-")}="{a[k]}"'
        extra_audio += f'      <audio id="{a["id"]}" class="clip" src="{a["src"]}" {attrs}></audio>\n'

index = f"""<!doctype html>
<html lang="ml">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #05080F; }}
      #grain {{ position: absolute; inset: 0; z-index: 50; opacity: 0.09; mix-blend-mode: overlay; pointer-events: none; }}
      #vignette {{ position: absolute; inset: 0; z-index: 51; pointer-events: none;
        background: radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.42) 100%); }}
      #captions {{ z-index: 60; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
{hosts}
      <svg id="grain" viewBox="0 0 1920 1080" width="1920" height="1080" xmlns="http://www.w3.org/2000/svg">
        <filter id="grain-f"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/>
        <feColorMatrix type="saturate" values="0"/></filter>
        <rect width="1920" height="1080" filter="url(#grain-f)"/>
      </svg>
      <div id="vignette"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="captions"
        data-width="1920" data-height="1080"></div>
{chr(10).join(voices)}
{extra_audio}    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set({{}}, {{}}, {TOTAL});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(ROOT, "index.html"), "w").write(index)
json.dump(timeline, open(os.path.join(ROOT, "build", "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(f"built {len(timeline)} scenes, total {TOTAL:.1f}s, voice files: {sum(1 for s in timeline for l in s['lines'] if l[4])}")
for sc in timeline:
    print(f"  {sc['id']:8s} {sc['start']:7.2f} +{sc['dur']:5.2f}")
