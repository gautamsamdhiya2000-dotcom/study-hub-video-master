# Hindi / Devanagari & 3D Map Production Guardrails

## 1. Devanagari Shaping & Typography (Crucial on Windows & Colab Linux)

- **Do not use Pillow (`PIL.ImageDraw`) for Hindi script** unless `PIL.features.check('raqm')` returns `True` (without `libraqm`/`harfbuzz`, conjunct matras like `कि`, `र्ष`, `क्ष` break visually).
- Always render Hindi titles, cards, quiz options, and subtitles through **headless Chromium (`Playwright`)** or SVG using clean, wide-aperture Google fonts paired with **HarfBuzz** OpenType shaping:
  - **Recommended Font Stack:** `'Poppins', 'Noto Sans Devanagari', 'Mukta', 'Nirmala UI', sans-serif` (embed `Poppins-{Medium,SemiBold,Bold,ExtraBold}.ttf` + variable `NotoSansDevanagari-Var.ttf` via `@font-face` so Linux Colab renders identically to Windows). **Avoid ultra-condensed `Khand` for body, pins, or matra-heavy headings** — its tight ascender box clips `ि`, `ी`, `ं` and squashes conjuncts (`त्क`, `स्ना`).
  - **Zero Gradient Matra Clipping:** On `-webkit-background-clip: text` Devanagari headings, ALWAYS set `display: inline-block; line-height: 1.30; padding: 0.16em 0.12em 0.08em; overflow: visible;` — NEVER `line-height < 1.2` or top matras (`सिं`, `टी`, `रें`) will be sliced off flat!
  - **Preserve Conjunct Ligatures:** Keep `letter-spacing: 0` (normal) on Devanagari text (`font-feature-settings: "kern" 1, "liga" 1; text-rendering: optimizeLegibility;`); apply negative tracking only to Latin/English kickers.
  - **3D Pins Geometry:** Render `.pin-stem` outside the `.pin-box` card border so stem ticks never overlap subtitle text inside the card.
- Wait for `document.fonts.ready` AND `img.decode()` before frame 0 capture.
- When animating gradient or gold-clipped Devanagari headings, clear `el.style.transform = ''` and `el.style.willChange = 'auto'` once settled (`p >= 1`) so text remains vector-sharp.

## 2. Three.js 3D GeoJSON Map Sync

- When downloading GeoJSON boundaries in Windows PowerShell where IPv6 stalls, use `curl.exe -4 -L ...` rather than `Invoke-WebRequest`.
- In `window.render(t)` loops that project 3D district pins into 2D HUD HTML labels:
  1. Update `camera.position` and `camera.lookAt(...)`.
  2. Call `camera.updateMatrixWorld()` **immediately inside `setCameraAt(t)`** *before* projecting vectors (`vec.project(camera)`). Otherwise screen pins lag one frame behind camera movement.
- Apply `cubicBezier(0.82, 0, 0.3, 1)` to district camera fly-ins and highlight card launches.
