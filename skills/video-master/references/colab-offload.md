# Google Colab GPU Offload (`colab-mcp`)

To keep local RAM (~16 GB), CPU (4 cores), and C: drive storage light, offload heavy GPU tasks to Google Colab via `colab-mcp`.

## 1. Connect Colab Session

1. Ask the user to have Google Colab open/signed in if needed, then invoke MCP tool:
   - Server: `colab-mcp`
   - Tool: `open_colab_browser_connection` (`{}`)
2. Verify connection succeeds (`true`) before generating or running notebook cells. Select GPU runtime (**T4 / L4**) in Colab when running 3D Cycles/EEVEE or MusicGen.

## 2. Offload #1 — Blender 3D Asset & Turntable Renders (for `colagem-camadas`)

Instead of installing Blender locally:
1. Upload the `.blend` asset, `config.json`, and `blender_giro.py` to Colab `/content/`.
2. Install headless Blender once per Colab session:
   ```bash
   apt-get update -qq && apt-get install -y -qq blender
   blender --background --factory-startup --python /content/blender_giro.py -- /content/config.json
   ```
3. Zip rendered RGBA + shadow-pass PNG layers (`tar -czf layers.tar.gz ...`) and pull them back to the local project's `assets/` folder for lightweight local composition.

## 3. Offload #2 — Local MusicGen BGM / Heavy Whisper / Diffusion

Instead of installing `torch` + `transformers` + `MusicGen` (~5–10 GB) locally:
1. Run `audiocraft` / `transformers` `facebook/musicgen-small` (or `medium`) in Colab GPU to render 16-bit 48 kHz `.wav` stems.
2. Download the `.wav` stem only — zero local PyTorch weight cache needed!
3. Same rule applies to heavy video diffusion models when `VRAM < 8 GB` locally.
