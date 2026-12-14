# Overview video: source

Everything needed to rebuild `docs/tpm-playbook-overview.mp4` (1920×1080, 30 fps, about 3:26, narrated).

| File | What it is |
|---|---|
| `scenes.html` | The 12 animated scenes. `renderAt(sceneId, t)` draws any scene at any time, so filming is deterministic. |
| `narration.md` | The narration script, one paragraph per scene |
| `narration.mp3` | The narration audio (ElevenLabs, voice "Mentor – Warm eLearning Narrator", `Rc3j8GOnxxctmITD7VzY`, model `eleven_v4`, take 1) |
| `words.json` | Word-level timestamps of `narration.mp3` (ElevenLabs Scribe) |
| `para_times.json` | Start time of each of the 12 paragraphs, plus the end of the last word |
| `timing.json` | Generated: animation cues mapped to spoken words, and the audio segment for each scene |
| `render_video.py` | The whole pipeline: timing → film → audio → mux |

```bash
pip install playwright numpy && playwright install chromium   # plus ffmpeg
python3 docs/video-src/render_video.py          # writes docs/video-src/tpm-playbook-overview.mp4
```

**Change a scene's look:** edit `scenes.html`, then run `render_video.py film mux` (the audio is unchanged unless the duration changes; if it does, run `audio` too).

**Change the narration:** edit `narration.md`, generate new speech, replace `narration.mp3`, regenerate `words.json` and `para_times.json`, adjust the cue words in `CUES` inside `render_video.py` if the wording changed, then run all steps.

After rendering, copy the MP4 to `docs/` here and to the root of the `raghuramrnair4u.github.io` repository (the portfolio embeds it).
