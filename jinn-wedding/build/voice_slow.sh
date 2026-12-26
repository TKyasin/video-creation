#!/bin/bash
# Record missing voice lines one at a time, within Gemini free-tier limits.
cd "$(dirname "$0")/.."
M=/root/.claude/skills/synced/a2b7c6bf-c7f3-41fe-bc45-f441dc79d032_8593beb0-798e-4b24-abde-d3c05dcc8e14/media-use/audio/scripts
export NODE_USE_ENV_PROXY=1 NODE_NO_WARNINGS=1 GEMINI_API_KEY=dummy-replaced-by-proxy
T=/tmp/claude-0/s/559418618321/scratchpad
for pass in 1 2 3 4; do
  missing=$(python3 -c "
import json,os
r=json.load(open('audio_request.json'))
print(' '.join(l['id'] for l in r['lines'] if not os.path.exists('assets/voice/'+l['id']+'.wav')))")
  [ -z "$missing" ] && { echo ALL DONE; exit 0; }
  for id in $missing; do
    python3 -c "
import json,sys
r=json.load(open('audio_request.json'));r['lines']=[l for l in r['lines'] if l['id']=='$id'];json.dump(r,open('$T/one.json','w'),ensure_ascii=False)"
    out=$(timeout 200 node $M/audio.mjs --request $T/one.json --out $T/one_meta.json --only tts 2>&1)
    if [ -f assets/voice/$id.wav ]; then echo "ok $id"; else echo "fail $id: $(echo "$out" | grep -o 'HTTP [0-9]*[^"]*"message":"[^"]\{0,90\}' | head -1)"; fi
    timeout 22 tail -f /dev/null
  done
done
echo "finished with missing: $missing"
