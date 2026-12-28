# Google Colab GPU Offload (`colab-mcp` & 3D Render Bundles)

Whenever **any 3D animation** (`Three.js Diorama`, `3D Maps`, `Blender --background`), `MusicGen`, or PyTorch workload is needed, ALWAYS offload rendering to **Google Colab GPU (T4 / L4)** instead of straining local CPU/RAM (~16 GB / 4 cores).

## 0. Standing Workflow Rules (User Mandate)

1. **Colab first for script-driven generation:** generate video + audio according to the script in **Google Colab** (TTS/SFX stems, 3D/AI shots). Every generated/AI video clip must be **<= 3 seconds** — split longer beats into multiple clips of 3.0s or less and stitch them; never generate a single clip/frame longer than 3s.
2. **DaVinci Resolve finishing always:** whatever output comes back from Colab is imported into **DaVinci Resolve** for the final edit — ASC CDL `STUDY HUB · Cinema Gold`, chapter markers, fade-in/out, H.264 MP4 export + `.drp` archive.
3. **Quota fallback:** if the Colab GPU quota is exhausted / T4 cannot be attached, record the block explicitly, finish the render on the local GPU in resume-safe segments (`*.done` checkpoints, JPEG q95 pipe -> libx264), and still perform the final edit/export in DaVinci Resolve. Never let a blocked Colab runtime stall the deliverable.

## 1. Connect Colab Session (`colab-mcp`)

1. Have Google Colab open & signed in on Chrome/Edge with the Colab MCP extension active, then invoke MCP tool:
   - Server: `colab-mcp`
   - Tool: `open_colab_browser_connection` (`{}`)
2. Note: ensure `"timeoutSeconds": 120` in `mcp_config.json` if Chrome/Edge pairing takes >30s, or switch directly to **Offload #3** below so progress never blocks.

## 2. Offload #1 — Three.js / Playwright 3D Diorama Full Film Render (Default for Any 3D Script!)

Keep fast **single-worker `--preview` still QA (`<= 20` frames)** local for quick layout verification, then package the full multi-thousand-frame 3D render onto **Google Colab GPU** with one command:

```bash
python "<PLUGIN_ROOT>/skills/video-master/scripts/colab_3d_packager.py" \
  --root "<PROJECT_ROOT>" \
  --entry "work/sindhu_3d_film/index.html" \
  --audio "<MASTER_AUDIO_MP3>" \
  --duration 352.46 \
  --prefix "sindhu_3d" \
  --output-name "PROJECT_3D_FINAL.mp4" \
  --out-dir "<PROJECT_ROOT>/output/colab_package"
```

That creates `<prefix>_colab_bundle.tar.gz` (all HTML/CSS/JS, Devanagari `.ttf` fonts, NASA relief maps, museum photos, audio) + `<prefix>_Colab_3D_Render.ipynb` configured for Colab Linux Chrome (`--no-sandbox --disable-dev-shm-usage`), automatically registering `/etc/glvnd/egl_vendor.d/10_nvidia.json` (`/usr/lib64-nvidia/libEGL_nvidia.so.0`) + full Playwright `chrome` binary (`--use-gl=angle --use-angle=gl-egl`) so Three.js runs on **real NVIDIA Tesla T4 WebGL hardware GPU (~11+ combined fps) + `h264_nvenc`** instead of falling back to slow CPU SwiftShader! Also always kill processes via explicit `/proc` PID checks (`os.kill(pid, SIGKILL)`) rather than `pkill -f` (which can kill its own `bash -lc` wrapper).

## 3. Offload #2 — Blender 3D Asset & Turntable Renders (for Custom 3D Models / `colagem-camadas`)

Instead of installing Blender locally:
1. Upload the `.blend` asset, `config.json`, and `blender_giro.py` to Colab `/content/`.
2. Install headless Blender once per Colab session:
   ```bash
   apt-get update -qq && apt-get install -y -qq blender
   blender --background --factory-startup --python /content/blender_giro.py -- /content/config.json
   ```
3. Zip rendered RGBA + shadow-pass PNG layers (`tar -czf layers.tar.gz ...`) and pull them back to the local project's `assets/` folder for lightweight local composition or DaVinci Resolve finishing.

## 4. Offload #3 — Local MusicGen BGM / Heavy Whisper / Diffusion

Instead of installing `torch` + `transformers` + `MusicGen` (~5–10 GB) locally:
1. Run `audiocraft` / `transformers` `facebook/musicgen-small` (or `medium`) in Colab GPU to render 16-bit 48 kHz `.wav` stems.
2. Download the `.wav` stem only — zero local PyTorch weight cache needed!
3. Same rule applies to heavy video diffusion models when `VRAM < 8 GB` locally.
