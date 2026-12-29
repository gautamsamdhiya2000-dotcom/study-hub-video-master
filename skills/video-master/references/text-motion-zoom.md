# Text Motion Graphics — Universal Zoom-In / Zoom-Out Rule

**Rule (user standing instruction):** whenever **any text/font starts on screen**, it must **zoom in** at its start; when that text ends, it must **zoom out**. Motion graphics are mandatory on every text overlay — never pop text in/out with a plain hard cut or opacity-only fade.

Reusable module: [`scripts/text_zoom_motion.js`](../scripts/text_zoom_motion.js) (zero dependencies, ES module, deterministic).

## 1. How It Works

```js
import { zoomState, setZoom } from './text_zoom_motion.js';

// inside window.render(t) — pure function of t, safe for parallel frame renderers
setZoom(el.card, zoomState(t, t0, t1, { inDur: 0.45, outDur: 0.5, from: 0.78, to: 0.84 }), '100% 0%');
```

- `zoomState(t, t0, t1, opts)` returns `{ scale, opacity, pin, pout }` inside the active window and `null` outside.
  - **Zoom-in:** `from -> 1.0` on `easeOutBack` (gentle overshoot settle) during `inDur`, opacity ramps `pin * 2.6`.
  - **Zoom-out:** `1.0 -> to` on `easeInOutCubic` during the last `outDur` seconds before `t1`, opacity fades out in the final 80% of `outDur` and is `0` exactly at `t1`.
- `t0` and `t1` must equal the exact lifetime of that specific text **content** — if a card changes text/phase (e.g. comparison 1/3 -> 2/3 -> 3/3, or quiz Q1 -> Q2), treat each phase as its own `[t0, t1]` window so new text zooms in and old text zooms out.
- Choose `transform-origin` by anchor: left-bottom (`0% 100%`) for lower thirds, top-right (`100% 0%`) for archival cards, bottom-center (`50% 100%`) for 3D pins, center for hero titles/stamps/quiz cards, edge-left for explanations, outer edges for outro columns.
- **Never use CSS `transition` / `animation` / `@keyframes`** for these overlays when frames are captured headlessly: the renderer calls `window.render(t)` out of order, so all motion must be a pure function of `t`.

## 2. Recommended Per-Overlay Presets

| Overlay / Text type | `from` | `to` | `inDur` | `outDur` | Origin | Notes |
|---|---|---|---|---|---|---|
| Hero title block | 0.72 | 0.80 | 0.60 | 0.55 | `50% 30%` | Stagger inner kicker/sub only if needed |
| Lower-third pill | 0.80 | 0.84 | 0.42 | 0.50 | `0% 100%` | Each new topic/text = new window |
| Archival paper card | 0.78 | 0.82 | 0.50 | 0.55 | `100% 0%` | Keep highlighter sweep inside unchanged |
| Red/ink stamp slam | 0.52 | 0.80 | 0.42 | 0.50 | `center center` | Big `from` gives punchy slam |
| Split comparison columns | 0.86 | 0.88 | 0.45 | 0.50 | `50% 0%` | Subtle scale for large panels |
| 3D projected pin pill | 0.82 | 0.83 | 0.45 | 0.50 | `50% 100%` | Per-pin `t0`/`t1`; scale from the dot |
| Quiz splash title | 0.72 | 0.80 | 0.50 | 0.45 | `50% 50%` | Sub can start `+0.18s` with `from 0.78` |
| Quiz question card | 0.88 | 0.90 | 0.45 | 0.50 | `50% 50%` | Window = question start -> next question start |
| Answer explanation box | 0.80 | 0.86 | 0.40 | 0.45 | `0% 50%` | Window = answer reveal -> question end |
| Outro HUD columns | 0.76–0.80 | 0.82–0.84 | 0.60 | 0.90 | outer edges | Zoom-out should finish before Resolve fade-out |

## 3. Checklist for Any New Film

1. List every DOM/Canvas text element with its exact `[t0, t1]` window(s) from `cues.json` (voice start / slot end).
2. Wrap each text block in a parent container (display/positioning) + inner child (animates `transform: scale()` + `opacity`), or apply directly if the block itself is positioned without transforms.
3. Apply `zoomState` for **both** start and end of **every** window, including dynamic swaps (questions, answers, comparison phases, pins).
4. Static broadcast chrome (channel logo, subject badge, progress hairline, timer ring) is exempt; text content inside cards is not.
5. Verify with preview stills at: `t0 + 0.05s` (small/faint), `t0 + inDur + 0.2s` (full scale 1, opacity 1), `t1 - 0.25s` (shrinking/fading), `t1 - 0.03s` (almost gone), and `t1 + 0.05s` (next content freshly popped in).
6. Confirm no text is clipped by `overflow: hidden` while scaled, and Devanagari matras stay intact at small scales.

## 4. Minimum Font Sizes (1920×1080, Standing Rule)

Keep all on-screen typography noticeably large, bold, and effortlessly readable on mobile:

- **Hero Titles:** `>= 96px` (`96–116px`)
- **Card / Section Headings & Fusion Cards:** `>= 42px` (`42–56px`)
- **Body / Lower-Thirds / Subtitles / Quiz Options:** `>= 30px` (`30–36px`)
- **3D Pin Titles / Badges / Chips:** `>= 24px` (`24–28px`)

## 5. Finishing Contract (Colab → DaVinci Resolve + Fusion)

Render and customize the source video/frames/audio in **Google Colab** first (with **every new picture/shot `<= 3.0s`** and these zoom motion graphics baked in), then download and finish in **DaVinci Resolve**: **Fusion cards / motion graphics** (with zoom-in/zoom-out text keyframes), ASC CDL `STUDY HUB · Cinema Gold` (Slope `1.040 1.023 0.988`, Offset `0.000 0.002 0.009`, Power `1.075 1.075 1.066`, Saturation `1.07`), chapter markers, short fade-in/out, H.264 MP4 export, and `.drp` archive. Keep the zoom-out of end-card text finished before Resolve's fade-out begins so the two don't fight.
