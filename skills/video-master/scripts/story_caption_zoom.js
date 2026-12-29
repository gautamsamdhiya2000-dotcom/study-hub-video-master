/**
 * Study Hub — Budhu Tales–Inspired Kinetic Story Caption Engine (16:9 & 9:16)
 * Reusable zero-dependency ES module for deterministic headless Chromium rendering.
 *
 * Implements:
 *  - Strict 2–3 word phrase chunking synced to voice timestamps
 *  - Pure t-driven Zoom-In (start) & Zoom-Out (end) per caption burst (no CSS transitions)
 *  - Clean bold white text + dark outline/drop-shadow (NO opaque rectangle blocking 3D scenes)
 *  - Power-word highlight in Gold (#fde047) with 1.12x punch scale
 *  - Standing minimum readable font sizes (16:9 >= 42–54px, 9:16 >= 52–64px)
 */

function clamp(x, a = 0, b = 1) { return Math.max(a, Math.min(b, x)); }
function easeOutBack(x, c1 = 1.42) {
  x = clamp(x);
  const c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
}
function easeInOutCubic(x) {
  x = clamp(x);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
}

/**
 * Splits a Hindi/Hinglish sentence into 2–3 word rhythmic caption chunks
 * spanning [tStart, tEnd] proportionally by character weight.
 */
export function buildWordChunks(text, tStart, tEnd, opts = {}) {
  const maxWords = opts.maxWords ?? 3;
  const minWords = opts.minWords ?? 2;
  const rawWords = String(text || '').trim().split(/\s+/).filter(Boolean);
  if (!rawWords.length) return [];

  const groups = [];
  let i = 0;
  while (i < rawWords.length) {
    const rem = rawWords.length - i;
    const take = rem === maxWords + 1 ? minWords : Math.min(maxWords, rem);
    groups.push(rawWords.slice(i, i + take).join(' '));
    i += take;
  }

  const weights = groups.map((g) => Math.max(3, g.length));
  const totalW = weights.reduce((a, b) => a + b, 0);
  const span = Math.max(0.25, tEnd - tStart);
  let cur = tStart;
  return groups.map((phrase, idx) => {
    const dur = span * (weights[idx] / totalW);
    const out = { text: phrase, t0: cur, t1: cur + dur };
    cur += dur;
    return out;
  });
}

function escapeHtml(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

/**
 * Wraps power words (numbers, years, or caller-supplied list) in bold golden highlight span.
 */
export function formatHighlight(phrase, powerWords = []) {
  const pSet = new Set(powerWords.map((w) => w.toLowerCase()));
  return phrase.split(/\s+/).map((w) => {
    const clean = w.toLowerCase().replace(/[.,!?;:"'()—–]/g, '');
    const isNum = /\d/.test(clean);
    if (isNum || pSet.has(clean)) {
      return `<span class="sh-cap-gold">${escapeHtml(w)}</span>`;
    }
    return escapeHtml(w);
  }).join(' ');
}

/**
 * Mounts the clean borderless kinetic caption element inside `parent`.
 * Works seamlessly for both Long 16:9 (1920x1080) and Short 9:16 (1080x1920).
 */
export function mountStoryCaption(parent, opts = {}) {
  const isVertical = opts.aspect === '9:16';
  const fontSize = opts.fontSize ?? (isVertical ? 58 : 48);
  const bottomPct = opts.bottomPct ?? (isVertical ? 24 : 11);

  if (!document.getElementById('sh-story-cap-css')) {
    const st = document.createElement('style');
    st.id = 'sh-story-cap-css';
    st.textContent = `
      .sh-story-cap-wrap {
        position: absolute; left: 6%; right: 6%; bottom: ${bottomPct}%;
        z-index: 35; pointer-events: none; text-align: center;
        display: flex; justify-content: center; align-items: center;
      }
      .sh-story-cap {
        display: inline-block;
        font-family: 'Poppins', 'Noto Sans Devanagari', 'Mukta', sans-serif;
        font-weight: 800; font-size: ${fontSize}px; line-height: 1.32;
        padding: 0.14em 0.18em; letter-spacing: 0; color: #ffffff;
        -webkit-text-stroke: 3px rgba(5, 8, 16, 0.92);
        paint-order: stroke fill;
        text-shadow:
          0 6px 22px rgba(0, 0, 0, 0.95),
          0 2px 6px rgba(0, 0, 0, 0.98);
        transform-origin: 50% 60%;
      }
      .sh-cap-gold {
        color: #fde047;
        display: inline-block;
        transform: scale(1.12);
        margin: 0 0.06em;
        filter: drop-shadow(0 0 18px rgba(250, 204, 21, 0.45));
      }
    `;
    document.head.appendChild(st);
  }

  const wrap = document.createElement('div');
  wrap.className = 'sh-story-cap-wrap';
  const node = document.createElement('div');
  node.className = 'sh-story-cap';
  wrap.appendChild(node);
  parent.appendChild(wrap);

  let lastKey = '';
  return {
    wrap,
    node,
    render(t, chunks, powerWords = []) {
      const hit = chunks.find((c) => t >= c.t0 && t < c.t1);
      if (!hit) {
        node.style.opacity = '0';
        return;
      }
      const key = `${hit.t0.toFixed(3)}|${hit.text}`;
      if (key !== lastKey) {
        lastKey = key;
        node.innerHTML = formatHighlight(hit.text, powerWords);
      }
      const dur = Math.max(0.2, hit.t1 - hit.t0);
      const inDur = Math.min(0.16, dur * 0.30);
      const outDur = Math.min(0.14, dur * 0.28);
      const pin = clamp((t - hit.t0) / inDur);
      const pout = clamp((t - (hit.t1 - outDur)) / outDur);
      const sIn = 0.78 + 0.22 * easeOutBack(pin);
      const sOut = 1.0 - 0.16 * easeInOutCubic(pout);
      const op = clamp(pin * 2.8) * (1 - clamp((pout - 0.25) / 0.75));
      node.style.transform = `scale(${(sIn * sOut).toFixed(4)})`;
      node.style.opacity = op.toFixed(3);
    },
  };
}
