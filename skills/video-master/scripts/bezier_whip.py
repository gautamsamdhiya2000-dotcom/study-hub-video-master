# -*- coding: utf-8 -*-
"""
Exact CSS cubic-bezier(x1, y1, x2, y2) solver (Newton-Raphson + bisection guard).
Default preset: cubic-bezier(0.82, 0, 0.3, 1) — slow anticipation, fast whip midpoint,
and long smooth settle (default hero duration: 1.0s).
"""
from __future__ import annotations

import argparse
from typing import Callable


def clamp(value: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return lo if value < lo else hi if value > hi else value


def cubic_bezier(x1: float = 0.82, y1: float = 0.0, x2: float = 0.3, y2: float = 1.0) -> Callable[[float], float]:
    """Return an easing function f(t) -> y matching CSS cubic-bezier(x1, y1, x2, y2)."""
    cx = 3.0 * x1
    bx = 3.0 * (x2 - x1) - cx
    ax = 1.0 - cx - bx
    cy = 3.0 * y1
    by = 3.0 * (y2 - y1) - cy
    ay = 1.0 - cy - by

    def sample_x(u: float) -> float:
        return ((ax * u + bx) * u + cx) * u

    def sample_y(u: float) -> float:
        return ((ay * u + by) * u + cy) * u

    def deriv_x(u: float) -> float:
        return (3.0 * ax * u + 2.0 * bx) * u + cx

    def ease(t: float) -> float:
        t = clamp(t)
        if t <= 0.0:
            return 0.0
        if t >= 1.0:
            return 1.0
        lo, hi, u = 0.0, 1.0, t
        for _ in range(8):
            err = sample_x(u) - t
            if abs(err) < 1e-7:
                return sample_y(u)
            if err < 0.0:
                lo = u
            else:
                hi = u
            dx = deriv_x(u)
            if abs(dx) < 1e-6:
                break
            nxt = u - err / dx
            u = nxt if lo < nxt < hi else 0.5 * (lo + hi)
        for _ in range(12):
            u = 0.5 * (lo + hi)
            err = sample_x(u) - t
            if abs(err) < 1e-7:
                break
            if err < 0.0:
                lo = u
            else:
                hi = u
        return sample_y(u)

    return ease


WHIP_CURVE = cubic_bezier(0.82, 0.0, 0.3, 1.0)


def reveal_duration(raw_dur: float = 0.55) -> float:
    """Scale reveal duration cleanly: hero beats reach 1.0s, fast micro-staggers avoid collisions."""
    return max(raw_dur, 1.0) if raw_dur >= 0.55 else max(raw_dur * 1.4, 0.55)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Evaluate CSS cubic-bezier easing curve.")
    ap.add_argument("--curve", nargs=4, type=float, default=[0.82, 0.0, 0.3, 1.0], metavar=("X1", "Y1", "X2", "Y2"))
    ap.add_argument("--steps", type=int, default=10)
    args = ap.parse_args()
    fn = cubic_bezier(*args.curve)
    print(f"cubic-bezier({args.curve[0]}, {args.curve[1]}, {args.curve[2]}, {args.curve[3]})")
    for i in range(args.steps + 1):
        t = i / args.steps
        print(f"  t={t:.2f} -> y={fn(t):.4f}")
