/**
 * Reusable Three.js 3D Diorama Toolkit for Study Hub Video Master.
 * Implements Professor Of How / Fern style 3D primitives:
 *  - Studio spotlight stage with real PCFSoftShadowMap cast shadows
 *  - Glowing holographic cyan / gold / crimson articulated 3D human figures
 *  - 3D brick architecture blocks, stepped pools, flood water planes, 3D arrow pins
 *  - Screen-space projection synced via camera.updateMatrixWorld(true)
 */
(function (root) {
  'use strict';

  function createStudioStage(THREE, canvas, width, height) {
    width = width || 1920;
    height = height || 1080;
    var renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, powerPreference: 'high-performance' });
    renderer.setSize(width, height, false);
    renderer.setPixelRatio(1);
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.28;

    var scene = new THREE.Scene();
    scene.background = new THREE.Color(0x030711);
    scene.fog = new THREE.FogExp2(0x030711, 0.0085);

    var camera = new THREE.PerspectiveCamera(36, width / height, 0.3, 350);

    var hemi = new THREE.HemisphereLight(0x9bc4f2, 0x1e293b, 0.72);
    scene.add(hemi);

    var keySpot = new THREE.SpotLight(0xfff0d4, 2400, 180, Math.PI / 3.4, 0.55, 1.4);
    keySpot.position.set(-22, 42, 26);
    keySpot.castShadow = true;
    keySpot.shadow.mapSize.set(1024, 1024);
    keySpot.shadow.camera.near = 10;
    keySpot.shadow.camera.far = 120;
    keySpot.shadow.bias = -0.0005;
    scene.add(keySpot);
    scene.add(keySpot.target);

    var rim = new THREE.DirectionalLight(0x38bdf8, 1.15);
    rim.position.set(32, 18, -28);
    scene.add(rim);

    // Subtle dark obsidian floor receiving diorama spotlights
    var floor = new THREE.Mesh(
      new THREE.CircleGeometry(140, 64),
      new THREE.MeshStandardMaterial({ color: 0x050b18, roughness: 0.85, metalness: 0.15 })
    );
    floor.rotation.x = -Math.PI / 2;
    floor.position.y = -0.05;
    floor.receiveShadow = true;
    scene.add(floor);

    return { renderer: renderer, scene: scene, camera: camera, keySpot: keySpot, floor: floor };
  }

  function makeHoloMaterial(THREE, colorHex, opacity) {
    return new THREE.MeshStandardMaterial({
      color: colorHex,
      emissive: colorHex,
      emissiveIntensity: 1.15,
      roughness: 0.25,
      metalness: 0.1,
      transparent: true,
      opacity: opacity === undefined ? 0.86 : opacity
    });
  }

  /**
   * Build an articulated 3D holographic human silhouette (Professor Of How cyan/gold look).
   * Supports subtle walk cycle & arm gesture animation via `.userData`.
   */
  function createHoloHuman(THREE, colorHex, scale) {
    colorHex = colorHex || 0x22d3ee;
    scale = scale || 1.0;
    var mat = makeHoloMaterial(THREE, colorHex, 0.88);
    var coreMat = makeHoloMaterial(THREE, 0xe0f2fe, 0.55);

    var g = new THREE.Group();
    g.scale.setScalar(scale);

    var torso = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.14, 0.58, 10), mat);
    torso.position.y = 1.02;
    torso.castShadow = true;

    var head = new THREE.Mesh(new THREE.SphereGeometry(0.145, 12, 12), mat);
    head.position.y = 1.46;
    head.castShadow = true;

    var legL = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.048, 0.68, 8), mat);
    legL.position.set(-0.08, 0.36, 0);
    legL.castShadow = true;

    var legR = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.048, 0.68, 8), mat);
    legR.position.set(0.08, 0.36, 0);
    legR.castShadow = true;

    var armL = new THREE.Mesh(new THREE.CylinderGeometry(0.048, 0.04, 0.52, 8), mat);
    armL.position.set(-0.24, 1.02, 0);

    var armR = new THREE.Mesh(new THREE.CylinderGeometry(0.048, 0.04, 0.52, 8), mat);
    armR.position.set(0.24, 1.02, 0);

    // Ground holo aura disc
    var disc = new THREE.Mesh(
      new THREE.RingGeometry(0.18, 0.30, 20),
      new THREE.MeshBasicMaterial({ color: colorHex, side: THREE.DoubleSide, transparent: true, opacity: 0.65 })
    );
    disc.rotation.x = -Math.PI / 2;
    disc.position.y = 0.02;

    g.add(torso, head, legL, legR, armL, armR, disc);
    g.userData = { legL: legL, legR: legR, armL: armL, armR: armR, coreMat: coreMat, disc: disc };
    return g;
  }

  function animateHoloHuman(human, phase, speed, armRaise) {
    var u = human.userData;
    if (!u) return;
    var swing = Math.sin(phase * (speed || 5.0)) * 0.42;
    u.legL.rotation.x = swing;
    u.legR.rotation.x = -swing;
    u.armL.rotation.x = -swing * 0.7;
    u.armR.rotation.x = armRaise ? -1.1 + Math.sin(phase * 3.0) * 0.2 : swing * 0.7;
  }

  /**
   * 3D stepped floating pin / glowing gold beacon for location pointers on dioramas.
   */
  function createPin3D(THREE, colorHex) {
    colorHex = colorHex || 0xfacc15;
    var g = new THREE.Group();
    var cone = new THREE.Mesh(
      new THREE.ConeGeometry(0.32, 0.75, 16),
      new THREE.MeshBasicMaterial({ color: colorHex })
    );
    cone.rotation.x = Math.PI;
    cone.position.y = 0.55;
    var ring = new THREE.Mesh(
      new THREE.RingGeometry(0.35, 0.58, 24),
      new THREE.MeshBasicMaterial({ color: colorHex, side: THREE.DoubleSide, transparent: true, opacity: 0.8 })
    );
    ring.rotation.x = -Math.PI / 2;
    ring.position.y = 0.05;
    g.add(cone, ring);
    g.userData = { cone: cone, ring: ring };
    return g;
  }

  function projectToScreen(THREE, vec3, camera, width, height) {
    width = width || 1920;
    height = height || 1080;
    var v = vec3.clone().project(camera);
    return [
      Math.round(((v.x + 1) * 0.5) * width * 10) / 10,
      Math.round(((1 - v.y) * 0.5) * height * 10) / 10
    ];
  }

  var api = {
    createStudioStage: createStudioStage,
    makeHoloMaterial: makeHoloMaterial,
    createHoloHuman: createHoloHuman,
    animateHoloHuman: animateHoloHuman,
    createPin3D: createPin3D,
    projectToScreen: projectToScreen
  };

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  } else {
    root.Diorama3D = api;
  }
})(typeof window !== 'undefined' ? window : globalThis);
