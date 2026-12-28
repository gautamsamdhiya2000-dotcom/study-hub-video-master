/**
 * STUDY HUB — Universal Text Zoom Motion (zero dependencies, deterministic)
 * ---------------------------------------------------------------------------
 * Standing rule: EVERY on-screen text / typography overlay must
 *   1) ZOOM-IN when it starts  (scale from ~0.72–0.86 -> 1.0 with subtle easeOutBack settle)
 *   2) ZOOM-OUT when it ends   (scale 1.0 -> ~0.80–0.90 + fade to 0)
 *
 * Pure functions of `t` (seconds) so frame-accurate WebGL/Chromium renders stay
 * seekable across parallel workers. Never use CSS transitions/animations for
 * these overlays because `window.render(t)` seeks to arbitrary frames.
 *
 * Usage inside `window.render(t)`:
 *   import { zoomState, setZoom, applyTextZoom } from './text_zoom_motion.js';
 *
 *   // Outer element display handled separately (e.g. display:flex / grid):
 *   setZoom(el.card, zoomState(t, tStart, tEnd, { inDur: 0.45, outDur: 0.5, from: 0.78, to: 0.84 }), '100% 0%');
 *
 *   // Or let applyTextZoom toggle display + animate the inner text wrapper:
 *   applyTextZoom(el.overlay, el.inner, t, tStart, tEnd, { display: 'flex', origin: '50% 30%', from: 0.74 });
 *
 * Recommended presets (see references/text-motion-zoom.md):
 *   hero title      : from 0.72, to 0.80, inDur 0.60, outDur 0.55, origin '50% 30%'
 *   lower third     : from 0.80, to 0.84, inDur 0.42, outDur 0.50, origin '0% 100%'
 *   archival card   : from 0.78, to 0.82, inDur 0.50, outDur 0.55, origin '100% 0%'
 *   stamp slam      : from 0.52, to 0.80, inDur 0.42, outDur 0.50, origin 'center center'
 *   split compare   : from 0.86, to 0.88, inDur 0.45, outDur 0.50, origin '50% 0%'
 *   3D pin pill     : from 0.82, to 0.83, inDur 0.45, outDur 0.50, origin '50% 100%'
 *   quiz card       : from 0.88, to 0.90, inDur 0.45, outDur 0.50, origin '50% 50%'
 *   quiz explanation: from 0.80, to 0.86, inDur 0.40, outDur 0.45, origin '0% 50%'
 *   outro HUD       : from 0.76–0.80, to 0.82–0.84, inDur 0.60, outDur 0.90
 */

export function clamp(x, lo = 0, hi = 1) { return Math.min(hi, Math.max(lo, x)); }

export function easeInOutCubic(x) {
  x = clamp(x);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
}

/** easeOutBack with gentle 1.35 overshoot: range=0.22 overshoots scale by ~1.5%. */
export function easeOutBack(x, c1 = 1.35) {
  x = clamp(x);
  const c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
}

/**
 * Returns null outside [t0, t1]; otherwise { scale, opacity, pin, pout }.
 * `t0..t1` must match the exact frame range the overlay content is on screen.
 */
export function zoomState(t, t0, t1, opts = {}) {
  if (t < t0 - 1e-6 || t > t1 + 1e-6) return null;
  const inDur = opts.inDur ?? 0.45;
  const outDur = opts.outDur ?? 0.55;
  const from = opts.from ?? 0.78;
  const to = opts.to ?? 0.84;
  const pin = clamp((t - t0) / inDur);
  const pout = clamp((t - (t1 - outDur)) / outDur);
  const sIn = from + (1 - from) * easeOutBack(pin);
  const sOut = 1 - (1 - to) * easeInOutCubic(pout);
  const opacity = clamp(pin * 2.6) * (1 - clamp((pout - 0.2) / 0.8));
  return { scale: sIn * sOut, opacity, pin, pout };
}

/** Applies zoom transform + opacity to a node. Hidden state => opacity 0. */
export function setZoom(node, st, origin = 'center center') {
  if (!node) return;
  if (!st) { node.style.opacity = '0'; return; }
  node.style.transformOrigin = origin;
  node.style.transform = Math.abs(st.scale - 1) < 0.0005 ? 'none' : `scale(${st.scale.toFixed(4)})`;
  node.style.opacity = st.opacity.toFixed(3);
}

/**
 * Convenience: toggles `outer.style.display` and zooms `inner`.
 * opts.display = 'block' | 'flex' | 'grid' (default 'block'); opts.origin as CSS transform-origin.
 */
export function applyTextZoom(outer, inner, t, t0, t1, opts = {}) {
  const visible = t >= t0 - 1e-6 && t <= t1 + 1e-6;
  if (outer) outer.style.display = visible ? (opts.display || 'block') : 'none';
  if (inner) setZoom(inner, zoomState(t, t0, t1, opts), opts.origin || 'center center');
  return visible;
}
