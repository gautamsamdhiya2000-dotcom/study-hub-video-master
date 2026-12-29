# Reference Style Guide: Semi-Realistic 3D Character Story Cinema (`Budhu Tales` / `2p-2P7CEhA4`)

- **Reference URL:** https://youtube.com/shorts/2p-2P7CEhA4
- **Channel / Title:** `Budhu Tales` — *"Raja Ki Angoothi Par Likhe 4 Shabd Ne Badal Di Zindagi 💍 #shorts #king"*
- **Observed Specs (verified via `yt-dlp` + `ffprobe` + frame sheets on 2026-12-29):**
  - Format: Vertical **`9:16`** (`30fps`, `131.35s` / `2:11` story Short)
  - Traction: **`2,387,118` views · `53,031` likes** (uploaded `2026-12-18`)
  - Detected scene cuts (`scene > 0.18`): **`34` cuts** (~`3.8s` average; fast `1–3s` bursts during hook & climax)

---

## 1. Visual Grammar (What Makes This Style Viral)

1. **Consistent Semi-Realistic 3D Characters (NOT stick figures / NOT holo silhouettes):**
   - Lock **1 hero character sheet + 1 mentor/supporting character sheet** before rendering any clip (same face, beard/hair, costume, crown/uniform across every single shot).
   - Detailed **textured medieval/historical clothing** (gold-embroidered tunic, leather belt, jeweled crown, coarse woven vest).
   - Full **expressive acting**: stunned collapse, intense gaze, quiet listening, bowed head in humility, triumphal march.

2. **Grounded, Rich 3D Environments (Real PBR Depth):**
   - Textured **stone brick walls, timber beams, wooden doors, sunlit castle windows, royal red-gold throne room, village bazaar stalls, overflowing treasure chest, burning castle at night, green mountain battle plain**.
   - **Natural + motivated lighting:** warm window key light, flickering torch/firelight interiors, moody desaturated dark shadows (never flat studio lighting).
   - **Shallow depth of field (bokeh)** on over-the-shoulder dialogue shots so the viewer's eye locks straight onto the speaking character.

3. **Cinema Camera Coverage (Never Static!):**
   - **Action Cold Open (`0–12s`):** start mid-motion (celebration chaos, fall, prop close-up) — zero slow title card intros!
   - **Over-the-Shoulder (OTS) Dialogue:** alternate A ↔ B speakers with shifting focus and subtle shoulder framing.
   - **Tight Emotional Close-Ups:** faces, eyes, bowed head, glistening crown, silver ring engraving.
   - **Macro Prop Inserts:** overflowing gold/jewels, engraved object on wooden bench, key historical artifact.
   - **Wide Establishing / Bookend Shots:** village market courtyard, green valley march, burning night palace, mirror opening shot at the end with inverted emotional meaning.

4. **Minimal, Clean Kinetic Subtitles (Zero Clutter):**
   - **2–4 words per beat**, centered horizontally in the **lower-third safe zone (`~72–76%` from top in `9:16`)**.
   - Bold clean sans-serif (**white text + crisp dark drop shadow**, NO heavy opaque box blocking the 3D scene).
   - Pair with our **standing Study Hub upgrades:**
     - **Zoom-in / zoom-out** pop on each phrase swap (`text_zoom_motion.js` or Resolve Fusion `Size` keyframes)
     - **Large readable font size** (`>= 30–36px` subtitles, `>= 42–56px` key highlight quote card like `"ये भी गुज़र जाएगा"`, `>= 96px` optional short title pop)
     - **Strict `<= 3.0s` new-shot/picture cap** (`<= 90 frames @ 30fps`) — even tighter & punchier than the reference's `~3.8s` average!

---

## 2. Viral Story Arc Blueprint (`~90–135s` Story / History Short)

| Beat Window | Role | Visual Pattern | Audio / SFX |
| --- | --- | --- | --- |
| `0–12s` | **Cold Action Hook** | High-energy opening shot (chaos, fall, conflict, mystery) | Heavy hit / crash / whoosh + urgent narration |
| `12–41s` | **Problem / Impossible Demand** | OTS dialogue, deadline, stakes clearly framed | Low tension drone + sharp vocal pacing |
| `41–71s` | **Failed Search → Humble Solution** | Macro treasure/fail montage → humble artisan/scholar close-up | Metallic clinks → quiet breath + soft flute/pad |
| `71–105s` | **Reversal & Climax (Loss → Rise)** | Fire/fall wide shot → mountain march → throne return | War drums, fire crackle, cinematic riser |
| `105–131s` | **Bookend Mirror + Moral/Takeaway** | Echo opening shot with inverted meaning + bowed head / quiet wisdom | Deep calm chord, crisp final line (`"ये भी गुज़र जाएगा"`) |

*(Adapt directly to **History / GK / JPSC / Motivational Stories** — e.g., Ashoka Kalinga transformation, Birsa Munda Ulgulan, Vedic Dasarajna battle, Buddha's realization, or moral parables!)*

---

## 3. Study Hub Production Pipeline (Standing Rules Applied)

1. **Character & World Lock (First):**
   - Generate consistent **Reference Image A/B** for Hero + Mentor + key locations before video generation.
2. **Google Colab GPU Rendering (Mandatory First):**
   - Generate/render every **`<= 3.0s` (`<= 90f @ 30fps`)** shot on **Google Colab** (`colab-mcp` or `.ipynb` + `.tar.gz`):
     - Preferred engines: **Blender `--background` (EEVEE/Cycles) with rigged GLB characters**, **Wan2.1-VACE / Depth-Anything-V2 photoreal character+CGI passes**, or **Three.js PBR + `cinematic_fx.js` (11-system FX)** (PBR + PMREM, ridged fractal terrain, foliage, GPU particles, city, SSR, Gerstner waves, ray-marched vapor, volumetric clouds, god rays, anamorphic lens + DoF).
     - **Fresh new picture/angle every `<= 3.0s`** — never hold a still or single angle `> 3.0s`.
   - Synthesize clean Hindi/Hinglish storytelling VO (`Edge TTS` / `Kokoro` / uploaded voice) + layered SFX (impacts, fire, footsteps, whoosh, calm drone).
3. **Download → DaVinci Resolve Finishing (Mandatory):**
   - Assemble all `<= 3.0s` clips on Timeline (`9:16` `1080×1920 @ 30fps` for Shorts/Reels, or `16:9` `1920×1080 @ 30fps` for longform).
   - Add **Fusion cards / `TextPlus` motion graphics** for key punchlines & quotes with **Zoom-In / Zoom-Out** keyframes and **LARGE bold typography**.
   - Grade with moody **ASC CDL** (`Cinema Gold` / warm fire highlights + cool deep shadows, subtle saturation lift) — never flat raw output.
   - Export `H.264 Master` (`bt709`, `+faststart`, `AAC 48 kHz stereo`) + save `.drp` archive.

---

## 4. When to Activate This Reference

Use this style whenever the user asks for:
- **"Budhu Tales type video"**, **"story reel"**, **"moral / king / historical character story"**, **"semi-realistic 3D animated Short"**, or references `https://youtube.com/shorts/2p-2P7CEhA4`.
- Contrast with `diorama-3d.md` (*Professor Of How* analytical spotlight map/diorama style for exam lectures & Geography/Polity breakdowns). Use **`budhu-tales-3d-cinema-style.md`** when **character emotion, narrative acting, and dramatic story arcs** lead the video!
