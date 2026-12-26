# video-creation

Malayalam story videos built in code with [HyperFrames](https://hyperframes.heygen.com) (HTML rendered to video).

## ജിന്നുകളുടെ കല്യാണം / The Jinn Wedding

| Folder | What it is |
|---|---|
| `jinn-wedding/` | The full 4-minute film (1920×1080). `script.json` holds the Malayalam lines and English subtitles; `build/build.py` turns it plus `build/scenes.py` and `build/art.py` into `index.html` and `compositions/`. Voice lines are in `assets/voice/`, sound effects in `assets/sfx/`, music in `assets/music/`. |
| `jinn-short/` | The 43-second vertical trailer (1080×1920) for YouTube Shorts and Instagram Reels, cut from clips of the film. |
| `jinn-story/` | The "1 or 2?" comment-bait story image (`story.html`). |
| `videos/` | Upload kit: titles, descriptions, tags (`YOUTUBE-UPLOAD.md`), credits, thumbnail and covers. |

Rendered videos are not stored here (they are build output). To make them again:

```bash
cd jinn-wedding && python3 build/build.py && npx hyperframes render -q delivery
cd jinn-short && npx hyperframes render -q delivery
```

Credits are in `videos/CREDITS.txt`. The narration was generated with Google Gemini text-to-speech; the scripts send a placeholder key that the network proxy replaces, so no key is stored in this repository.
