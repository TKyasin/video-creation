"""Record missing narration lines straight from Gemini TTS (generateContent), one at a time."""
import json, os, base64, subprocess, time, urllib.request, urllib.error, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
req = json.load(open("audio_request.json"))
MODELS = sys.argv[1:] or ["gemini-3.8-flash-tts"]
MODEL = MODELS.pop(0)
STYLE = ("Read this Malayalam line like a storyteller telling a true ghost story late at night: "
         "low, calm, hushed and suspenseful, unhurried, with small dramatic pauses")
proxy = urllib.request.ProxyHandler({"https": os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")})
import ssl
ctx = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
opener = urllib.request.build_opener(proxy, urllib.request.HTTPSHandler(context=ctx))
todo = [l for l in req["lines"] if not os.path.exists(f"assets/voice/{l['id']}.wav")]
while todo:
    line = todo[0]
    out = f"assets/voice/{line['id']}.wav"
    body = {"contents": [{"parts": [{"text": f"{STYLE}:\n{line['text']}"}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": req["voice"]}}}}}
    r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                               data=json.dumps(body).encode(), headers={"Content-Type": "application/json",
                                                                        "x-goog-api-key": "dummy-replaced-by-proxy"})
    try:
        d = json.load(opener.open(r, timeout=180))
        part = next(p for p in d["candidates"][0]["content"]["parts"] if "inlineData" in p)
        pcm = base64.b64decode(part["inlineData"]["data"])
        open("/tmp/claude-0/s/559418618321/scratchpad/line.pcm", "wb").write(pcm)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i",
                        "/tmp/claude-0/s/559418618321/scratchpad/line.pcm", out], check=True)
        print("ok", line["id"], MODEL, flush=True)
        todo.pop(0)
    except urllib.error.HTTPError as e:
        msg = e.read().decode()
        daily = "PerDay" in msg or "per day" in msg.lower()
        print("fail", line["id"], e.code, "daily" if daily else msg[:160].replace("\n", " "), flush=True)
        if e.code == 429 and not daily:
            time.sleep(40)
            continue
        if e.code == 429 and MODELS:
            MODEL = MODELS.pop(0); print("switching to", MODEL, flush=True)
            time.sleep(22)
            continue
        if e.code == 429 and not MODELS:
            print("ALL MODELS LIMITED", flush=True); break
        todo.pop(0)
    except Exception as e:
        print("fail", line["id"], repr(e)[:200], flush=True)
        todo.pop(0)
    time.sleep(22)
missing = [l["id"] for l in req["lines"] if not os.path.exists(f"assets/voice/{l['id']}.wav")]
print("missing:", missing)
