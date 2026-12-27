# Study Hub Video Master Rules

- Keep this machine light: cap parallel Chromium/FFmpeg render workers at `4` on 4-core / 16 GB laptops (`<= 2` FFmpeg threads per worker), stream JPEG (`q95`) frames over pipes rather than dumping raw PNG sequences to disk, and delete temporary segment folders (`work/segs/run_*`) immediately after muxed MP4 verification passes.
- Route heavy GPU workloads (Blender `--background` 3D renders, MusicGen / PyTorch / local video diffusion) to Google Colab via `colab-mcp` (`open_colab_browser_connection`) instead of installing multi-GB GPU packages locally.
- For Hindi / Devanagari motion typography on Windows, render text in headless Chromium (`Nirmala UI`, `Mukta`, `NotoSerifDevanagari`, or `Khand`) or SVG; never rely on Pillow without `raqm`/`harfbuzz`. Clear `will-change` and `transform` once an element settles (`p >= 1`) so gradient text stays crisp.
- Default motion curve for hero entrances and wipes is `cubic-bezier(0.82, 0, 0.3, 1)` (`1.0s` hero reveals, `0.55s–0.75s` micro-staggers), matching opacity fade ahead of the midpoint whip (`fd <= 0.42s`).
- Never overwrite existing finished exports (`_FINAL.mp4`, `_RESOLVE_EDIT.mp4`) or timelines without backing up source animation files first.
