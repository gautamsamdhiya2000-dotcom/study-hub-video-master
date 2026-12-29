---
name: video-master
description: Master script scanner and lightweight orchestrator for all local video workflows (Edit Labs AI, HyperFrames, Explainer Video, Video Use, Remotion, Deterministic Chromium Hindi Chapters, Three.js 3D GeoJSON Maps, DaVinci Resolve Free MCP) with cubic-bezier(0.82, 0, 0.3, 1) whip easing, Cinematic 11-System WebGL2 FX (PBR, ridged fractal terrain, procedural foliage/city, particle sim, SSR, ocean wave spectrum, ray-marched vapor, volumetric clouds, god rays, anamorphic lens), mandatory large-size text zoom-in/zoom-out motion graphics (text_zoom_motion.js), strict <= 3.0s (90f @ 30fps) max per new picture/frame/shot pacing rule, and mandatory Google Colab rendering/customization -> download -> DaVinci Resolve finishing (Fusion cards, motion graphics, color grading). Activate whenever the user supplies a new video script, PDF, audio VO, raw footage, or asks to edit or create any video/reel so the right engine runs with low local CPU/RAM load.
---

# Video Master — Script Scanner & Production Router

This skill is the single entry point whenever you receive a **new script, PDF, audio track, topic, or video file**. Instead of loading dozens of large engines blindly or installing heavy GPU software locally, scan the input once, route to the lightest exact workflow, apply the `cubic-bezier(0.82, 0, 0.3, 1)` motion curve, offload GPU jobs to Google Colab if needed, and clean temporary render segments automatically.

## 1. Always Start by Scanning the Script / Media

Run `scan_script.py` first (`<PLUGIN_ROOT>` is the installed `study-hub-video-master` directory):

```bash
python "<PLUGIN_ROOT>/skills/video-master/scripts/scan_script.py" --input "<script_or_media_path>"
# or inline prompt text:
python "<PLUGIN_ROOT>/skills/video-master/scripts/scan_script.py" --text "<topic_or_script>"
```

The scanner returns JSON containing:
- `archetype` (`hindi_chapter_long`, `map_3d_reel`, `podcast_viral_cut`, `archive_collage_reel`, `editorial_vox_reel`, `talking_head_edit`, `illustrated_story_reel`, `explainer_general`)
- `language` (`hi_devanagari`, `hinglish_mixed`, `en_or_hinglish`, plus `requires_chromium_shaping`)
- `recommended_skills` (ordered stack of already-installed engines)
- `motion_preset` (`cubic-bezier(0.82, 0, 0.3, 1)`, `1.0s` hero duration)
- `colab_offload` (`recommended`, `threejs_webgl_3d`, `blender_3d`, `musicgen_bgm`) — **Always `true` whenever designing or rendering ANY 3D animation**
- `resource_guardrails` (`render_workers` capped safely to avoid RAM exhaustion)

## 2. Route to the Matching Installed Engine

Load **only** the matching reference/skill instead of activating everything:
- **Cinematic 3D Documentary / Story / Chapter Videos (DEFAULT for any history, GK, documentary, or "3D animation" script):** read `references/diorama-3d.md`, `references/cinematic-fx-11.md` and `references/colab-offload.md`, build scenes with `scripts/diorama_engine.js` + the film-grade 11-system layer `scripts/cinematic_fx.js` (PBR materials, ridged fractal terrain, procedural foliage, particle simulation, procedural city, screen-space reflections, ocean/Gerstner wave spectrum, ray-marched vapor, volumetric clouds, god rays, anamorphic lens), run lightweight local `--preview` stills ONLY (`<= 20` frames) for visual layout QA, and offload full 3D rendering to **Google Colab** (`colab-mcp` or `scripts/colab_3d_packager.py`).
- **Semi-Realistic 3D Character Story Shorts / Moral & Historical Drama (`Budhu Tales` / `2p-2P7CEhA4` style):** read `references/budhu-tales-3d-cinema-style.md` — consistent hero/mentor 3D character sheets, PBR medieval/historical environments, OTS dialogue + close-ups + macro prop inserts + cold action hook, minimal 2–4 word kinetic subtitles (large bold zoom-in/out), `<= 3.0s` fresh shots on **Google Colab**, finished in **DaVinci Resolve** (Fusion cards + moody Cinema Gold CDL + SFX).
- Full lookup across installed local engines -> read `references/routing-matrix.md`.
- **Cue-driven 3D film engine (V3/V4 pattern, default for full 8:30 films rendered locally):** read `references/cue-driven-engine.md` — cues JSON as single source of truth, `window.__ready`/`window.__seek()` renderer contract, contiguous cue windows, `_lastQ` precompute, bounded oscillation cameras, 8-segment checkpointed Chromium render, smoke-still QA before launch.
- Hindi / Devanagari typography or Three.js 3D GeoJSON maps -> read `references/hindi-devanagari.md`.
- **Text motion graphics (mandatory on every film):** read `references/text-motion-zoom.md` and use `scripts/text_zoom_motion.js` — every on-screen text/font zooms in at its start and zooms out at its end (pure `t`-driven `zoomState()`, no CSS transitions).
- 3D Animation (Three.js / Blender Cycles) or MusicGen BGM -> read `references/colab-offload.md` (routes via `colab-mcp` or `colab_3d_packager.py`). **Standing workflow:** ALWAYS render and customize video + audio in **Google Colab** first, then **download and edit/finish in DaVinci Resolve** (`resolve-free-mcp`: **Fusion cards / motion graphics**, **ASC CDL color grading**, markers, fades, H.264 export). **Strict `<= 3.0s` new-picture cap:** never hold or reuse any single picture, frame, still, image, generated/AI clip, shot, or camera angle longer than `3.0s` (`<= 90` frames @ `30fps`) — swap to a **fresh NEW picture/visual/shot every `<= 3.0s`**.
- Color grading (ASC CDL), markers, or timelines in DaVinci Resolve Free 21.2+ -> activate `resolve-free-mcp`.

## 3. Standard Motion Curve (`cubic-bezier(0.82, 0, 0.3, 1)`)

Use `scripts/bezier_whip.js` (for HTML/Canvas/Three.js timelines) or `scripts/bezier_whip.py` (for Python/PIL/FFmpeg keyframe pipelines).

- **Behavior:** slow anticipation (`t=0.3 -> 0.068`, `t=0.5 -> 0.338`) -> explosive whip (`t=0.6 -> 0.708`) -> long silky settle (`t=0.8 -> 0.962 -> 1.0`).
- **Hero reveals & wipes:** `duration = 1.0s` (`revealDuration()` handles both hero >= 0.55s and tight micro-staggers >= 0.55s).
- **Opacity lead:** fade in over `fd <= 0.42s` before the midpoint whip so objects are visible during acceleration.
- **Crisp text rule:** drop `will-change` and `transform` when `p >= 1` (`rev()` settle).
- **Text zoom-in / zoom-out & large font rule (mandatory):** every text/font overlay (Chromium OR DaVinci Resolve Fusion card) must pop in with a zoom-in on its first frame and shrink+fade with a zoom-out before its last frame. Use `zoomState(t, t0, t1, { inDur, outDur, from, to })` + `setZoom(node, state, origin)` from `scripts/text_zoom_motion.js` inside `window.render(t)`; give every text change/phase (Q1->Q2, comparison 1/3->2/3->3/3, answer reveal) its own window. Keep fonts large and bold at 1080p: hero `>= 96px`, headings/cards `>= 42px`, body/lower-thirds/subtitles/quiz `>= 30px`, pins/badges `>= 24px`. Full presets & checklist: `references/text-motion-zoom.md`.

## 4. Audio-First Sync & Low-Load Rendering

1. **Transcribe before cutting/timing:** use existing local `faster-whisper` (`1.2.1`), `whisper-cli.exe` (`whisper-cpp`), or `edit-labs-ai`'s cached `large-v3-turbo` model. Do not re-download models if already cached.
2. **Low-RAM Chromium rendering:** stream JPEG (`q95`) frames over stdin pipe into FFmpeg (`libx264`, `yuv420p`, `bt709`, `+faststart`, `AAC 48 kHz stereo`) with `<= 4` workers and `<= 2` threads/worker.
3. **Never touch finished originals:** output new edits cleanly (e.g., `_BEZIER_FINAL.mp4`) and back up edited JS timelines (`.bak`).
4. **QA + Auto-Clean:** inspect `ffprobe` + contact-sheet JPG visually, then remove intermediate `work/segs/run_*` directories once muxed output is verified.
