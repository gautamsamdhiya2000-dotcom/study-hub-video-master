# Cinematic 11-System WebGL2 / GLSL FX Suite (`cinematic_fx.js`)

Upgrade layer for every **3D documentary / 3D animation** built with `diorama_engine.js`. It turns flat low-poly dioramas into film-grade scenes using **11 real GPU systems** (zero external CDN / asset downloads — works identically on Google Colab Tesla T4 EGL and local Chromium).

Source: [`scripts/cinematic_fx.js`](../scripts/cinematic_fx.js) (ES module, `import ... from './cinematic_fx.js'`).

## 1. The 11 Systems (API Map)

| # | System | Export | Technique | Main options / notes |
| --- | --- | --- | --- | --- |
| 1 | **PBR materials** | `createPMREMEnvironment(THREE, renderer)` + `makePBRSet(THREE, kind, rx, ry)` | Procedural `CanvasTexture` albedo + normal map (from height field) + roughness canvas, baked into a PMREM HDR studio environment (`scene.environment`) | `kind`: `brick`, `wood`, `iron`, `sandstone`, `grass`, `soil`; spread into `MeshStandardMaterial` (`{ ...pbr.brick, color }`) |
| 2 | **Ridged fractal terrain** | `buildRidgedFractalTerrain(THREE, opts)` (+ `ridgedFbm2(x, y, octaves)`) | 6-octave ridged multifractal fBM displacement on a `PlaneGeometry`, vertex-coloured by altitude (valley green -> ochre mid -> snow peak), flat arena centre | `width, depth, segX, segZ, maxHeight, flatRadius, ridgeScale, seedOffset, tintLow, tintMid, tintPeak, centerZ, valleyAxis` |
| 3 | **Procedural foliage** | `buildProceduralFoliage(THREE, opts)` | `InstancedMesh` wind-animated grass / barley tufts (custom `ShaderMaterial` with `uTime`, `uSunDir`) + low-poly peepal / palm groves | `count, areaW, areaD, avoidRects, baseY, seed, treeSpots` |
| 4 | **Particle simulation** | `createParticleSimulation(THREE, opts)` | GPU `ShaderMaterial` `Points`: looping dust motes, rising embers, anvil sparks, pollen; colours lerp `colorA -> colorB` over lifetime | `count, mode ('dust' / 'embers' / 'sparks' / 'pollen'), origin, spread, colorA, colorB, size` |
| 5 | **Procedural city** | `buildProceduralCity(THREE, brickPBR, woodPBR, opts)` | Procedural Vedic / ancient settlement: fortified mud-brick rampart arc + watchtowers, gates, timber Torana, thatched huts, stepped Sabha/altar with fire glow + flickering point light | `pos, scale, seed`; returns `{ group, update(t) }` |
| 6 | **Screen-space / planar reflections** | `pipeline.renderReflection(scene, camera, waterY, waterMeshes)` in `createCinematicPostPipeline` | Mirrored-camera reflection render target (`reflRT`, half-res) with water meshes hidden, sampled by the ocean shader with Fresnel weighting | Pass the water `Mesh` objects so they are hidden only during the reflection pass |
| 7 | **Ocean wave spectrum** | `createOceanWaveMesh(THREE, opts)` | 8-harmonic Gerstner wave GLSL: vertex displacement + analytic normal, Jacobian foam crests, deep/shallow colour ramp, sun scatter, optional live reflection sampler (`useReflection`) | `width, depth, segX, segZ, deepColor, shallowColor, foamAmount, waveAmp, useReflection` |
| 8 | **Ray-marched vapor** | `createRayMarchedVapor(THREE, opts)` | 14-step volumetric fBM inside a `BackSide` box: yajna smoke, Himalayan river mist, forge steam | `size [x,y,z], pos, color, density, speed, rise` |
| 9 | **Volumetric clouds** | `createVolumetricCloudDome(THREE)` | 16-step ray-marched cumulus slab inside a sky dome sphere with directional silver lining, horizon->zenith gradient, sun colour | Returns `Mesh`; call `dome.material.uniforms.uTime.value = t` each frame; `uCoverage`, `uSunDir` tweakable |
| 10 | **God rays** | `createCinematicPostPipeline(THREE, renderer, 1920, 1080)` -> `renderPost(scene, camera, { sunWorld, rayStrength, rayColor, flareStrength, bokeh, t })` | Final full-screen pass: 24-tap radial crepuscular shafts toward the projected sun position (`sunWorld.clone().project(camera)`), optional bokeh defocus for HUD/quiz backdrops | `rayStrength ~0.42`, `rayColor 0xffcf87`, `bokeh 0..1` |
| 11 | **Anamorphic lens** | Same `renderPost` pass | Horizontal 13-tap streak flare (cool blue `0x60b6ff` + warm amber mix), radial chromatic aberration + micro barrel distortion, vignette, animated film grain | `flareStrength ~0.45`, grain `0.022`, vignette `0.36` |

## 2. Integration Recipe (Per Scene)

```js
import {
  createPMREMEnvironment, makePBRSet, createVolumetricCloudDome,
  createCinematicPostPipeline, buildRidgedFractalTerrain,
  buildProceduralFoliage, createParticleSimulation, buildProceduralCity,
  createOceanWaveMesh, createRayMarchedVapor,
} from './cinematic_fx.js';

// Once at boot:
scene.environment = createPMREMEnvironment(THREE, renderer);
scene.add(createVolumetricCloudDome(THREE));
const post = createCinematicPostPipeline(THREE, renderer, 1920, 1080);
const pbr = {
  brick: makePBRSet(THREE, 'brick', 3, 2), wood: makePBRSet(THREE, 'wood', 2, 2),
  iron: makePBRSet(THREE, 'iron', 2, 2), sandstone: makePBRSet(THREE, 'sandstone', 2, 2),
  grass: makePBRSet(THREE, 'grass', 4, 3), soil: makePBRSet(THREE, 'soil', 4, 3),
};

// Per scene: terrain + city + foliage + river/ocean + vapor + particles
const terrain = buildRidgedFractalTerrain(THREE, { maxHeight: 7.2, flatRadius: 6.5 });
const city = buildProceduralCity(THREE, pbr.brick, pbr.wood, { pos: [0.4, 0.08, -4.4], scale: 0.66, seed: 31 });
const river = createOceanWaveMesh(THREE, { width: 30, depth: 4.2, useReflection: true });
const smoke = createRayMarchedVapor(THREE, { pos: [0, 1.4, 0.4], density: 0.62 });

// Per frame (the render(t) loop):
group.userData.update(t);                       // uTime on grass/ocean/vapor/clouds/particles
const refl = post.renderReflection(scene, camera, WATER_Y, [river]);
river.material.uniforms.uReflTex.value = refl;
post.renderPost(scene, camera, { t, sunWorld: SUN_POS, rayStrength: 0.42, flareStrength: 0.45 });
```

Rules:
- Every animated FX object exposes `update(t)` (or `userData.update(t)`) — call it in the deterministic `window.render(t)` loop so frames stay **seekable** for parallel segment rendering.
- Keep HUD / text / Devanagari overlays in DOM above the WebGL canvas (`#stage`); apply `bokeh: 0.85` on quiz scenes to soften the 3D backdrop behind the HUD.
- Choose one post pipeline per page (it owns `sceneRT`, `reflRT`, god rays + anamorphic lens + grade).

## 3. Render / Performance Rules

- **Full 3D render only on Google Colab GPU** (T4 / L4): unlock NVIDIA EGL ICD (`/etc/glvnd/egl_vendor.d/10_nvidia.json` -> `/usr/lib64-nvidia/libEGL_nvidia.so.0`), launch Chromium with `--use-gl=angle --use-angle=gl-egl --enable-webgl --ignore-gpu-blocklist --no-sandbox --disable-dev-shm-usage --headless=new`, encode with `h264_nvenc` (`-preset p5 -cq 18`), 2 workers x 6 segments with Drive checkpoints (`colab-offload.md`, `colab_3d_packager.py`).
- **Local PC:** only quick `--preview` stills (`<= 20` frames) to verify composition.
- Particle counts: dust ~300-400, embers/sparks ~120-220; ocean `segX <= 128`; terrain `segX <= 112`. These keep T4 WebGL at interactive preview speed while looking film-grade at 1080p.

## 4. QA Checklist

1. God rays + anamorphic streaks visible around bright sun / lantern glows; no blown-out white frame.
2. Water shows reflected sky + sun glint + foam on wave crests; no z-fighting at river banks.
3. Grass/barley sways with wind; peepal canopies are not floating above the terrain.
4. Yajna smoke / forge steam / river mist rise slowly and never show a hard box edge (`BackSide`, `depthWrite: false`).
5. Clouds show a moving cumulus field + silver rim toward the sun; horizon blends into the fog colour.
6. Terrain shows sharp ridgelines with snow caps and a flat diorama stage in the centre.
7. PBR brick / wood / iron catch warm highlights from `scene.environment` (not flat `MeshLambertMaterial` look).

## 5. Proven Production Example

`STUDY_HUB_V2_Vedic_Kal` (Day 2 Video 2 — वैदिक काल, 540 s, 16,200 frames @ 30 fps): v2 "CINEMA ULTRA" adds all 11 systems on top of `diorama_engine.js` — ridged fractal Himalayas, Gerstner river + SSR, volumetric cloud dome, yajna ray-marched smoke, 560+ instanced grass tufts, Kuru-Panchala procedural city, GPU dust/ember/spark particles, god rays + anamorphic streaks. Files: `work/vedic_3d_film/{cinematic_fx.js, main_vedic.js, scenes_vedic.js, style_vedic.css}`, bundle `vedic_3d_colab_bundle_v2.tar.gz`, notebook `STUDY_HUB_V2_Vedic_Kal_CINEMA_ULTRA_V2.ipynb`.
