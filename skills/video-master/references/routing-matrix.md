# Engine Routing Matrix

Activate **only** the engine matching `scan_script.py`'s output so context and RAM stay light:

| Archetype / Job | Aspect | Primary Installed Skill / Engine | Render / Tool Path | Notes |
| --- | --- | --- | --- | --- |
| Long Hindi / Bilingual Educational Chapter, History or Cinematic 3D Documentary (`yXEQo3Zse1w` style) | `16:9` | `video-master:diorama-3d` (`diorama_engine.js` Three.js Studio Diorama + Holo 3D Actors + Bright NASA Map + Archival Sweeps) + `cinematic_fx.js` 11-System Film FX (PBR, fractal terrain, foliage, particles, city, SSR, ocean spectrum, raymarched vapor/clouds, god rays, anamorphic) | **Google Colab GPU (`colab-mcp` / `colab_3d_packager.py`)** + Resolve CDL | **Never render static bullet-card slides**; read `cinematic-fx-11.md`; **offload full 3D renders to Google Colab** (`<= 20` preview stills local only). |
| 3D Map GK / Current Affairs Reel (district extrusions, pins, HUD) | `9:16` | Three.js WebGL + GeoJSON + `bezier_whip.js` | **Google Colab GPU** (`colab-offload.md`) or fast `<= 20` preview locally; `curl -4` GeoJSON | Call `camera.updateMatrixWorld()` before pin projection; follow Nitish/editorial zoom-in style over dark glowing borders. |
| Long Video -> Viral Shorts / Podcast Cuts | `9:16` | `edit-labs-ai:corte-viral` | Runs on `venv-corte` (`faster-whisper` + YuNet face framing) | Always confirm speaker cuts and transcript timings first. |
| Vox-Style Motion Graphics Explainer | `9:16` | `edit-labs-ai:motion-vox` or `explicador-vox` | Uses `venv-motion` + cached `large-v3-turbo` | Pair with `bezier_whip` transitions. |
| Archive / Documentary Paper Collage | `9:16` | `edit-labs-ai:motion-arquivo`, `colagem-camadas`, `colagem-historia` | Offload Blender `--background` 3D renders via `colab-offload.md` | Avoid installing Blender/heavy 3D models on C: drive. |
| Declarative Editable HTML Timeline + Preview Studio | `16:9` / `9:16` | `hyperframes` + `hyperframes-cli` + `media-use` | `npx hyperframes lint && npx hyperframes check --json` | Built-in `whisper-cpp` and Kokoro TTS supported. |
| 100 Templates Documentary / SaaS Spotlight Map / Dual-Aspect QA | Both | `explainer-video` | Deterministic Canvas/Three.js + `readcheck.mjs --aspect both` | Strong `readcheck` overlap & margin gate. |
| Talking Head / Vlog / Raw Footage Cuts & Overlays | `16:9` / `9:16` | `video-use` + `video-editing` | Word-aligned Scribe/Whisper cuts + 30ms segment `afade` + captions last | Never cut mid-word; pad cut edges 30–200ms. |
| 2.5D Illustrated Story Reel (Image Stills + Audio VO Envelope) | `9:16` | Playwright HTML + CV Connected-Component Cutout + VO envelope | Flood-fill outer corners cleanly (avoid rectangular protection boxes) | Anchor character contact shadow directly to feet/sole bottom. |
| Final Finishing Grade, Markers & Timeline Assembly | Both | `resolve-free-mcp` | DaVinci Resolve Free 21.2+ (`RLB_METADATA_TRANSPORT=true`) | Use ASC CDL (`SetCDL`); `SetLUT` fails in Free scripting sandbox. |
