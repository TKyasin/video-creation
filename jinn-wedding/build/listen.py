"""Ask Gemini to transcribe a voice file with timestamps (QA, since I cannot listen)."""
import json, base64, sys, os, ssl, urllib.request
f = sys.argv[1]
q = sys.argv[2] if len(sys.argv) > 2 else ("Transcribe this audio exactly, in the language(s) spoken, with a start "
     "timestamp in seconds for each sentence or phrase, formatted like [0.0] text. Note any English speech separately.")
ctx = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
op = urllib.request.build_opener(urllib.request.ProxyHandler({"https": os.environ.get("HTTPS_PROXY")}),
                                 urllib.request.HTTPSHandler(context=ctx))
body = {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(open(f, "rb").read()).decode()}},
                                {"text": q}]}]}
r = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent",
                           data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": "dummy"})
d = json.load(op.open(r, timeout=180))
print(d["candidates"][0]["content"]["parts"][0]["text"])
