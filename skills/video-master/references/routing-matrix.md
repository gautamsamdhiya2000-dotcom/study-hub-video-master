# Engine Routing Matrix

Activate **only** the engine matching `scan_script.py`'s output so context and RAM stay light:

| Archetype / Job | Aspect | Primary Installed Skill / Engine | Render / Tool Path | Notes |
| --- | --- | --- | --- | --- |
| Long Hindi / Bilingual Educational Chapter (Intro -> Map -> Sites -> Quiz Timer -> Outro) | `16:9` | Custom Deterministic HTML/JS Stage (`window.render(t)`) + `bezier_whip.js` | Multi-worker Playwright JPEG pipe -> FFmpeg `libx264` + Resolve CDL | Use headless Chromium for Devanagari shaping (`Nirmala UI` / `Mukta`). Cap at `4` workers. |
| 3D Map GK / Current Affairs Reel (district extrusions, pins, HUD) | `9:16` | Three.js WebGL + GeoJSON + `bezier_whip.js` | Fetch GeoJSON (`curl -4` on IPv4), call `camera.updateMatrixWorld()` before pin projection | Follow Nitish/editorial zoom-in style over dark glowing borders. |
| Long Video -> Viral Shorts / Podcast Cuts | `9:16` | `edit-labs-ai:corte-viral` | Runs on `venv-corte` (`faster-whisper` + YuNet face framing) | Always confirm speaker cuts and transcript timings first. |
| Vox-Style Motion Graphics Explainer | `9:16` | `edit-labs-ai:motion-vox` or `explicador-vox` | Uses `venv-motion` + cached `large-v3-turbo` | Pair with `bezier_whip` transitions. |
| Archive / Documentary Paper Collage | `9:16` | `edit-labs-ai:motion-arquivo`, `colagem-camadas`, `colagem-historia` | Offload Blender `--background` 3D renders via `colab-offload.md` | Avoid installing Blender/heavy 3D models on C: drive. |
| Declarative Editable HTML Timeline + Preview Studio | `16:9` / `9:16` | `hyperframes` + `hyperframes-cli` + `media-use` | `npx hyperframes lint && npx hyperframes check --json` | Built-in `whisper-cpp` and Kokoro TTS supported. |
| 100 Templates Documentary / SaaS Spotlight Map / Dual-Aspect QA | Both | `explainer-video` | Deterministic Canvas/Three.js + `readcheck.mjs --aspect both` | Strong `readcheck` overlap & margin gate. |
| Talking Head / Vlog / Raw Footage Cuts & Overlays | `16:9` / `9:16` | `video-use` + `video-editing` | Word-aligned Scribe/Whisper cuts + 30ms segment `afade` + captions last | Never cut mid-word; pad cut edges 30–200ms. |
| 2.5D Illustrated Story Reel (Image Stills + Audio VO Envelope) | `9:16` | Playwright HTML + CV Connected-Component Cutout + VO envelope | Flood-fill outer corners cleanly (avoid rectangular protection boxes) | Anchor character contact shadow directly to feet/sole bottom. |
| Final Finishing Grade, Markers & Timeline Assembly | Both | `resolve-free-mcp` | DaVinci Resolve Free 21.2+ (`RLB_METADATA_TRANSPORT=true`) | Use ASC CDL (`SetCDL`); `SetLUT` fails in Free scripting sandbox. |
