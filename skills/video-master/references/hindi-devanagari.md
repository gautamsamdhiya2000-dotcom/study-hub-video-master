# Hindi / Devanagari & 3D Map Production Guardrails

## 1. Devanagari Shaping (Crucial on Windows)

- **Do not use Pillow (`PIL.ImageDraw`) for Hindi script** unless `PIL.features.check('raqm')` returns `True` (without `libraqm`/`harfbuzz`, conjunct matras like `कि`, `र्ष`, `क्ष` break visually).
- Always render Hindi titles, cards, quiz options, and subtitles through **headless Chromium (`Playwright`)** or **HyperFrames/SVG** using:
  - Embedded fonts (`Mukta`, `NotoSerifDevanagari`, `TiroDevanagariHindi`, `Khand`, `RozhaOne` via `@font-face`) or Windows system `Nirmala UI`.
- Wait for `document.fonts.ready` AND `img.decode()` before frame 0 capture.
- When animating gradient or gold-clipped Devanagari headings, clear `el.style.transform = ''` and `el.style.willChange = 'auto'` once settled (`p >= 1`) so text remains vector-sharp.

## 2. Three.js 3D GeoJSON Map Sync

- When downloading GeoJSON boundaries in Windows PowerShell where IPv6 stalls, use `curl.exe -4 -L ...` rather than `Invoke-WebRequest`.
- In `window.render(t)` loops that project 3D district pins into 2D HUD HTML labels:
  1. Update `camera.position` and `camera.lookAt(...)`.
  2. Call `camera.updateMatrixWorld()` **immediately inside `setCameraAt(t)`** *before* projecting vectors (`vec.project(camera)`). Otherwise screen pins lag one frame behind camera movement.
- Apply `cubicBezier(0.82, 0, 0.3, 1)` to district camera fly-ins and highlight card launches.
