/**
 * Drop-in browser / Node ES helper for exact CSS cubic-bezier(0.82, 0, 0.3, 1)
 * ("whip-ease": slow anticipation -> fast whip midpoint -> silky settle, 1.0s hero default).
 */
(function (root) {
  'use strict';

  function clamp(x, lo, hi) {
    lo = lo === undefined ? 0 : lo;
    hi = hi === undefined ? 1 : hi;
    return x < lo ? lo : x > hi ? hi : x;
  }

  function cubicBezier(x1, y1, x2, y2) {
    var cx = 3 * x1, bx = 3 * (x2 - x1) - cx, ax = 1 - cx - bx;
    var cy = 3 * y1, by = 3 * (y2 - y1) - cy, ay = 1 - cy - by;
    function sampleX(u) { return ((ax * u + bx) * u + cx) * u; }
    function sampleY(u) { return ((ay * u + by) * u + cy) * u; }
    function derivX(u) { return (3 * ax * u + 2 * bx) * u + cx; }

    return function (t) {
      t = clamp(t);
      if (t <= 0) return 0;
      if (t >= 1) return 1;
      var lo = 0, hi = 1, u = t;
      for (var i = 0; i < 8; i++) {
        var x = sampleX(u) - t;
        if (Math.abs(x) < 1e-7) return sampleY(u);
        if (x < 0) lo = u; else hi = u;
        var dx = derivX(u);
        if (Math.abs(dx) < 1e-6) break;
        var next = u - x / dx;
        u = (next > lo && next < hi) ? next : 0.5 * (lo + hi);
      }
      for (var j = 0; j < 12; j++) {
        u = 0.5 * (lo + hi);
        var err = sampleX(u) - t;
        if (Math.abs(err) < 1e-7) break;
        if (err < 0) lo = u; else hi = u;
      }
      return sampleY(u);
    };
  }

  var whip = cubicBezier(0.82, 0, 0.3, 1);

  function revealDuration(rawDur) {
    var d = rawDur === undefined ? 0.55 : rawDur;
    return d >= 0.55 ? Math.max(d, 1.0) : Math.max(d * 1.4, 0.55);
  }

  var api = {
    clamp: clamp,
    cubicBezier: cubicBezier,
    whip: whip,
    revealDuration: revealDuration,
    CURVE: [0.82, 0, 0.3, 1]
  };

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  } else {
    root.BezierWhip = api;
  }
})(typeof window !== 'undefined' ? window : globalThis);
