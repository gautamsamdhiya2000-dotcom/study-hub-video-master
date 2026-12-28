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

## 2. Google Colab Rendering + DaVinci Finishing Rule (Mandatory for Full 3D Production)

- **Design + quick visual preview locally (`<= 20` stills via `--preview`)**, then **ALWAYS execute the full multi-thousand-frame 3D animation render on Google Colab** (`colab-mcp` GPU runtime, or packaged into a 1-click GPU `.ipynb` + `.tar.gz` via `scripts/colab_3d_packager.py`).
- Generated/AI video clips made in Colab must each be **<= 3 seconds** (split longer beats into multiple <= 3s clips and stitch); audio + visuals must follow the supplied script / `cues.json` timings.
- Bring back only the finished `.mp4` (or RGBA Blender layers) for **DaVinci Resolve (`resolve-free-mcp`)** final editing: ASC CDL `STUDY HUB · Cinema Gold`, chapter markers, fade-in/out, H.264 MP4 export and `.drp` archive.
- If Colab GPU quota is exhausted today, record the block and fall back to resume-safe local GPU segment rendering, then finish in DaVinci Resolve.
- **Text motion graphics:** every on-screen text/font zooms in at its start and zooms out at its end — use `scripts/text_zoom_motion.js` and `references/text-motion-zoom.md` (no CSS transitions; pure `t`-driven `zoomState`).

## 3. Film-Grade 11-System FX Layer (Mandatory Upgrade)

Flat low-poly dioramas are the floor, not the ceiling. Layer `scripts/cinematic_fx.js` over every `diorama_engine.js` scene — full API, options, integration recipe and QA checklist in [`cinematic-fx-11.md`](cinematic-fx-11.md):

1. **PBR materials** — `createPMREMEnvironment` + `makePBRSet` (procedural albedo/normal/roughness maps).
2. **Ridged fractal terrain** — `buildRidgedFractalTerrain` (6-octave ridged multifractal fBM).
3. **Procedural foliage** — `buildProceduralFoliage` (wind-animated `InstancedMesh` grass/barley + groves).
4. **Particle simulation** — `createParticleSimulation` (GPU dust / embers / sparks / pollen).
5. **Procedural city** — `buildProceduralCity` (fortified ramparts, Torana, huts, Sabha + fire glow).
6. **Screen-space reflections** — `pipeline.renderReflection(scene, camera, waterY, [waterMeshes])`.
7. **Ocean wave spectrum** — `createOceanWaveMesh` (8-harmonic Gerstner GLSL + Jacobian foam).
8. **Ray-marched vapor** — `createRayMarchedVapor` (14-step volumetric smoke / mist / steam).
9. **Volumetric clouds** — `createVolumetricCloudDome` (16-step ray-marched cumulus sky dome).
10. **God rays** — `pipeline.renderPost(..., { sunWorld })` (24-tap radial crepuscular shafts).
11. **Anamorphic lens** — same post pass (horizontal streak flare, chromatic aberration, vignette, grain).

Keep HUD/Devanagari text in DOM above the canvas; `bokeh: 0.85` on quiz scenes softens the 3D backdrop. Every FX object must expose `update(t)` for seekable deterministic frames.
