# Reference Style Guide: Semi-Realistic 3D Character Story Cinema (`Budhu Tales` / `2p-2P7CEhA4`)

- **Reference URL:** https://youtube.com/shorts/2p-2P7CEhA4
- **Channel / Title:** `Budhu Tales` — *"Raja Ki Angoothi Par Likhe 4 Shabd Ne Badal Di Zindagi 💍 #shorts #king"*
- **Observed Specs (verified via `yt-dlp` + `ffprobe` + `ebur128` + FFT + frame sheets on 2026-12-29):**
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

---

## 2. Motion Graphics & Kinetic Typography (Measured from Frame Crops)

Exact subtitle pattern verified from `ref_subtitle_motion.jpg` (`13.5–15.7s` & `61.5–63.5s` @ `4 fps`):

- **Phrase chunking:** strictly **2–3 words per burst** (e.g., `"agli subah"` → `"usne apne"` → `"sabse buddhimaan"`, `"chupchaap suna"` → `"phir muskuraya"` → `"Usne ek"`).
- **Beat duration:** **`0.5s – 1.0s` per caption** locked tightly to spoken syllables — never full paragraph blocks!
- **Visual styling:**
  - Bold white geometric sans (`#FFFFFF`, `Poppins ExtraBold` / `Noto Sans Devanagari Bold`)
  - **Crisp dark `2–3px` outline + soft black drop shadow** — **NO heavy background rectangle** covering the 3D artwork!
  - Anchor: horizontally centered at **`~72–76%` from top** (`9:16` Shorts safe zone, clear of bottom buttons & captions).
  - Case cue: lowercase mid-sentence (`"phir muskuraya"`), Capital first letter on a new sentence (`"Usne ek"`).
- **Study Hub Mandatory Standing Upgrades (Layered Over Reference):**
  - **Zoom-In / Zoom-Out on EVERY phrase & Fusion card:** pop in `0.78 → 1.0` (`0.14s` `easeOutBack`) at beat start, shrink out `1.0 → 0.85` (`0.12s` `easeInOutCubic`) at beat end (`scripts/text_zoom_motion.js` or DaVinci Resolve Fusion `Size` keyframes).
  - **LARGE Readable Font Size:** **`>= 48–62px`** on `1080×1920` Shorts captions (**`>= 36–44px`** on `1920×1080`), **`>= 72–96px`** golden `#FDE047` hero/moral quote pop (`"ये भी गुज़र जाएगा"`), **`>= 42–56px`** Fusion chapter/emphasis cards.
  - **Power-word highlight:** shift single twist words (numbers, dates, moral words) to **Gold `#FDE047`** or **Warm Amber `#F59E0B`** with a slightly larger punch scale (`1.12×`).
  - **Strict `<= 3.0s` new-shot/picture cap** (`<= 90 frames @ 30fps`) — cut to a fresh picture/angle at least every `3.0s`!

---

## 3. Sound Design, EQ & Mastering Recipe (Measured via `ebur128` + FFT)

Direct audio measurements from `ref.mp4` (`131.35s`, `48 kHz` stereo):

| Metric | Measured Value | How to Reproduce |
| --- | --- | --- |
| **Integrated Loudness** | **`-15.3 LUFS`** | `loudnorm=I=-15.3:LRA=3.6:TP=-3.0` (mobile Shorts punch) |
| **Loudness Range (`LRA`)** | **`3.6 LU`** | Tight broadcast voice compression — every whisper stays audible |
| **True Peak** | **`-3.3 dBFS`** | Clean headroom, zero clipping/distortion |
| **Silence Ratio (`< -38 dB`)** | **`27.1%`** | **Crucial secret:** do NOT drown stories in wall-to-wall BGM! Drop to near-silence right before twists & punchlines |
| **Dynamic Gap (`p95 - p10`)** | **`63.1 dB`** (`-12.6` vs `-75.7 dB`) | Strong contrast between quiet dramatic pauses & vocal accents |
| **Sharp Transients (`> +10 dB`)** | **`105` events** (`~0.8 / sec`) | Rhythmic voice + foley hits synced to cuts & expressions |

**Spectral Energy Profile (Warm Storytelling Voice):**
- `20–80 Hz` (Sub-bass): **`0.2%`** — clean high-pass filter below `80 Hz` so phone speakers stay crystal clear.
- `80–250 Hz` (Warmth / Chest Baritone): **`54.6%`** — warm deep narrator timbre (subtle low-mid shelf boost `+2.0 dB @ 160 Hz`).
- `250–2 kHz` (Voice Core): **`43.1%`** — crisp, centered storytelling clarity.
- `2–6 kHz` (Presence): **`1.5%`** & `6–11 kHz` (Air/SFX): **`0.6%`** — smooth, cinematic, zero harsh sibilance (`de-ess` / gentle high-shelf roll-off).

**Layered SFX Cue Map (Sync to Story Beats):**
- `0–12s` **Cold Hook:** heavy impact thud, goblet/glass clink, banquet murmur, sharp whoosh cut
- `12–41s` **Stakes / Dialogue:** wooden door creak, soft low tension drone (`-26 dB`, ducks to silence before key line!)
- `41–71s` **Search → Artisan:** gold coin clink / chest creak → quiet room tone → subtle anvil/chisel ring
- `71–105s` **Loss → Rise:** fire crackle + distant roar, hoof/footstep cadence, low war-drum pulse, sweeping riser
- `105–131s` **Bookend Moral:** cut BGM dead for `0.6s` right before `"ये भी गुज़र जाएगा"`, then warm calm tanpura/piano chord decay!

**FFmpeg Mastering Command Template (Matches Reference Profile):**
```bash
ffmpeg -i raw_mix.wav -af "highpass=f=80,equalizer=f=160:t=q:w=1.2:g=2.0,acompressor=threshold=-20dB:ratio=3.5:attack=12:release=140:makeup=2,loudnorm=I=-15.3:LRA=3.6:TP=-3.0" -ar 48000 -ac 2 mastered.wav
```

---

## 4. Viral Story Arc Blueprint (`~90–135s` Story / History Short)

| Beat Window | Role | Visual Pattern | Audio / SFX |
| --- | --- | --- | --- |
| `0–12s` | **Cold Action Hook** | High-energy opening shot (chaos, fall, conflict, mystery) | Heavy hit / crash / whoosh + urgent narration |
| `12–41s` | **Problem / Impossible Demand** | OTS dialogue, deadline, stakes clearly framed | Low tension drone + sharp vocal pacing |
| `41–71s` | **Failed Search → Humble Solution** | Macro treasure/fail montage → humble artisan/scholar close-up | Metallic clinks → quiet breath + soft flute/pad |
| `71–105s` | **Reversal & Climax (Loss → Rise)** | Fire/fall wide shot → mountain march → throne return | War drums, fire crackle, cinematic riser |
| `105–131s` | **Bookend Mirror + Moral/Takeaway** | Echo opening shot with inverted meaning + bowed head / quiet wisdom | `0.6s` silence → calm chord, crisp final line |

*(Adapt directly to **History / GK / JPSC / Motivational Stories** — e.g., Ashoka Kalinga transformation, Birsa Munda Ulgulan, Vedic Dasarajna battle, Buddha's realization, or moral parables!)*

---

## 5. Study Hub Production Pipeline (Standing Rules Applied)

1. **Character & World Lock (First):**
   - Generate consistent **Reference Image A/B** for Hero + Mentor + key locations before video generation.
2. **Google Colab GPU Rendering (Mandatory First):**
   - Render every **`<= 3.0s` (`<= 90f @ 30fps`)** shot on **Google Colab** (`colab-mcp` or `.ipynb` + `.tar.gz`): Blender `--background` (EEVEE/Cycles) with rigged GLB characters, `Wan2.1-VACE`, or Three.js PBR + `cinematic_fx.js` (11-system FX).
   - **Fresh new picture/angle every `<= 3.0s`** — never hold a still or single angle `> 3.0s`.
   - Synthesize warm baritone Hindi/Hinglish VO (`Edge TTS` / `Kokoro` / uploaded voice) + layered foley SFX, then master to **`-15.3 LUFS / LRA 3.6 / TP -3.0`** with intentional dramatic pauses (`20–27%` quiet/breathing room!).
3. **Download → DaVinci Resolve Finishing (Mandatory):**
   - Assemble all `<= 3.0s` clips on Timeline (`9:16` `1080×1920 @ 30fps` for Shorts/Reels, or `16:9` `1920×1080 @ 30fps` for longform).
   - Add **Fusion cards / `TextPlus` motion graphics** for 2–3 word kinetic captions & key quote cards with **Zoom-In / Zoom-Out** keyframes and **LARGE bold typography**.
   - Grade with moody **ASC CDL** (`Cinema Gold` / warm fire highlights + cool deep shadows, subtle saturation lift) — never flat raw output.
   - Export `H.264 Master` (`bt709`, `+faststart`, `AAC 48 kHz stereo`) + save `.drp` archive.

---

## 6. When to Activate This Reference

Use this style whenever the user asks for:
- **"Budhu Tales type video"**, **"story reel"**, **"moral / king / historical character story"**, **"semi-realistic 3D animated Short"**, or references `https://youtube.com/shorts/2p-2P7CEhA4`.
- Contrast with `diorama-3d.md` (*Professor Of How* analytical spotlight map/diorama style for exam lectures & Geography/Polity breakdowns). Use **`budhu-tales-3d-cinema-style.md`** when **character emotion, narrative acting, dramatic silence + foley sound design, 2–3 word zoom subtitles, and story arcs** lead the video!
