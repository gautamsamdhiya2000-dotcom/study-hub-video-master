# Cinematic 3D Diorama Documentary Style (Professor Of How Grammar)

Derived by visually inspecting reference 3D explainers (`Professor Of How` style). Whenever the user asks for **"3D animation"**, **"cinematic 3D video"**, or full-scene visual storytelling (never static slide-decks or bullet-point cards), enforce these concrete visual rules:

## 1. Visual Grammar Checklist (Mandatory)

1. **Continuous 3D Studio Diorama Stage (No Flat Slides):**
   - Float architectural models, terrain clusters, and props on a clean dark studio obsidian void (`#030711`) lit by focused overhead spotlights + soft `PCFSoftShadowMap` shadows.
   - Start with a wide aerial diorama shot, then physically dolly/orbit the 3D camera down into alleys, pools, gates, and interiors (`camera.updateMatrixWorld(true)` every frame).
2. **Holographic Cyan & Gold 3D Characters (No Uncanny Static Faces):**
   - Represent historical figures, crowds, workers, rulers, and soldiers as stylized articulated low-poly 3D human silhouettes with a translucent glowing cyan/ice-blue Fresnel/emissive rim (`#22d3ee`) or warm gold/crimson (`#f59e0b` / `#ef4444`) highlight for key actors.
3. **3D Floating Pins & Callout Pills (Instead of Text Walls):**
   - Keep text minimal on screen: anchor sleek yellow/gold downward arrow beacons and compact dark-glass label pills (`max 2–5 words`) directly to projected 3D world coordinates (`vector.project(camera)`).
4. **Vibrant High-Contrast NASA/Topographic Maps (Not Dark Muddy Deserts):**
   - Render maps with vivid ocean sapphire, high-contrast desert amber/green relief (`NASA BlueMarble_ShadedRelief_Bathymetry` boosted contrast + vibrancy), bright cyan/teal halo rings around cities, and thick glowing red/gold animated trajectory arcs.
5. **Archival Paper Highlighter Sweeps & Red Stamp Slams:**
   - For historical dates/laws/twists: show bright cream parchment sheets with sharp black serif print and animated yellow highlighter streaks; for plot twists/negations, blur the 3D diorama background slightly and slam a textured **red circular/rectangular stamp** with `cubic-bezier(0.82, 0, 0.3, 1)` whip motion.
6. **Physical Cause & Effect:**
   - Rising floods = actual translucent 3D animated water plane submerging brick walls.
   - Drainage = literal 3D street cross-section with stone slabs lifting to reveal flowing blue water particles.
   - Pacing: camera framing or focal 3D scene event changes every **4–6 seconds**.

## 2. Google Colab Rendering Rule (Mandatory for Full 3D Production)

- **Design + quick visual preview locally (`<= 20` stills via `--preview`)**, then **ALWAYS execute the full multi-thousand-frame 3D animation render on Google Colab** (`colab-mcp` GPU runtime, or packaged into a 1-click GPU `.ipynb` + `.tar.gz` via `scripts/colab_3d_packager.py`).
- Bring back only the finished `.mp4` (or RGBA Blender layers) for lightweight **DaVinci Resolve (`resolve-free-mcp`)** CDL grading and export.
