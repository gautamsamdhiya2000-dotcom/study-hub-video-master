# Study Hub Video Master (`study-hub-video-master`)

Lightweight **Master Script Scanner & Production Orchestrator** plugin designed to coordinate all video workflows from one clean router without bloating RAM, CPU, or disk storage.

## Why This Exists
Instead of duplicating gigabytes of media engines or installing heavy local GPU toolchains:
1. **Scan Any Script Once** (`scan_script.py`): pass a Hindi/English script, `.pdf`, `.mp3`/`.wav`, or raw topic and immediately get the matched engine stack, aspect ratio (`16:9` or `9:16`), Devanagari/Chromium shaping check, GPU offload recommendation, and safe worker count.
2. **Route to the Right Installed Engine** without double-loading unused skills (`edit-labs-ai`, `hyperframes`, `explainer-video`, `video-use`, `remotion-*`, Three.js 3D GeoJSON maps, Deterministic HTML/JS chapter templates, DaVinci Resolve Free MCP).
3. **Built-in Cinematic 3D Diorama Toolkit (`diorama-3d.md` + `diorama_engine.js`) + 11-System Film FX Suite (`cinematic-fx-11.md` + `cinematic_fx.js`) + Signature Whip Curve (`cubic-bezier(0.82, 0, 0.3, 1)` @ `1.0s`)**: shipped in [diorama_engine.js](skills/video-master/scripts/diorama_engine.js), [cinematic_fx.js](skills/video-master/scripts/cinematic_fx.js), [bezier_whip.js](skills/video-master/scripts/bezier_whip.js), and [bezier_whip.py](skills/video-master/scripts/bezier_whip.py) for spotlight-lit Three.js 3D architectural dioramas, glowing holographic 3D characters, bright topographic maps, and archival paper sweeps — upgraded to film grade with **PBR materials, ridged fractal terrain, procedural foliage, GPU particle simulation, procedural city, screen-space reflections, ocean/Gerstner wave spectrum, ray-marched vapor, volumetric clouds, god rays and anamorphic lens** (zero external CDN deps).
   - **Mandatory Text Zoom Motion Graphics (`text-motion-zoom.md` + `text_zoom_motion.js`)**: every on-screen text/font zooms in at its start and zooms out at its end (hero, lower-thirds, archival cards, stamps, split comparison, 3D pins, quiz cards/explanations, outro) via pure `t`-driven `zoomState()`.
   - **Standing workflow:** generate script-driven video + audio in **Google Colab** first (every generated/AI clip **<= 3 seconds**, script-locked), then finish the returned output in **DaVinci Resolve** (CDL `STUDY HUB · Cinema Gold`, chapter markers, fades, H.264 export, `.drp`). If Colab GPU quota is blocked, log it and use resume-safe local GPU segments, still finishing in Resolve.
   - New GPU/GLSL FX skill or upgrade? Add the reusable shader/module to `skills/video-master/scripts/`, document its API + QA checklist in `skills/video-master/references/`, and push to GitHub so every future 3D video inherits it.
4. **Stay Light on 4-Core / 16 GB Machines**:
   - Keeps local checks lightweight (`<= 20` quick `--preview` stills or `<= 4` workers for non-3D edits) and cleans `work/segs/run_*` after verified muxing.
   - Routes **ALL heavy 3D animation renders** (`Three.js Dioramas`, `3D Maps`, `Blender --background` Cycles/EEVEE) and MusicGen / PyTorch workloads to **Google Colab via `colab-mcp`** (or generated 1-click GPU `.ipynb` + `.tar.gz` bundles via [colab_3d_packager.py](skills/video-master/scripts/colab_3d_packager.py)).

## Structure

```text
study-hub-video-master/
├── plugin.json
├── assets/logo.svg
├── rules/AGENTS.md
└── skills/
    ├── video-master/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── routing-matrix.md
    │   │   ├── diorama-3d.md
    │   │   ├── cinematic-fx-11.md
    │   │   ├── hindi-devanagari.md
    │   │   ├── text-motion-zoom.md
    │   │   └── colab-offload.md
    │   └── scripts/
    │       ├── scan_script.py
    │       ├── diorama_engine.js
    │       ├── cinematic_fx.js
    │       ├── text_zoom_motion.js
    │       ├── colab_3d_packager.py
    │       ├── bezier_whip.py
    │       └── bezier_whip.js
    └── resolve-free-mcp/
        └── SKILL.md
```

## Quick Install (Antigravity Global Plugin)

Clone once and symlink/junction into `~/.gemini/config/plugins/` (so updates via `git pull` stay synced with zero duplicate disk copy):

```powershell
git clone https://github.com/gautamsamdhiya2000-dotcom/study-hub-video-master.git "$env:USERPROFILE\Developer\study-hub-video-master"
cmd /c mklink /J "$env:USERPROFILE\.gemini\config\plugins\study-hub-video-master" "$env:USERPROFILE\Developer\study-hub-video-master"
```

macOS / Linux:

```bash
git clone https://github.com/gautamsamdhiya2000-dotcom/study-hub-video-master.git ~/Developer/study-hub-video-master
ln -s ~/Developer/study-hub-video-master ~/.gemini/config/plugins/study-hub-video-master
```

## Test the Script Scanner & Whip Curve

```bash
python skills/video-master/scripts/scan_script.py --text "नया अध्याय: मौर्य साम्राज्य + 5 PYQ क्विज़ + JPSC Map"
python skills/video-master/scripts/bezier_whip.py
```

## License
MIT
