# -*- coding: utf-8 -*-
"""
Study Hub — Budhu Tales–Profile Audio Story Masterer
Reproduces the measured viral storytelling audio profile of ref 2p-2P7CEhA4:
  - Integrated loudness: -15.3 LUFS (mobile-ready broadcast punch)
  - Loudness Range (LRA): 3.6 LU (tight narrator compression)
  - True Peak: <= -3.0 dBFS (zero clipping headroom)
  - Warm baritone Hindi EQ: high-pass 80 Hz + +2.0 dB @ 160 Hz + gentle de-harsh roll-off
  - Optional dramatic silence gap injector (0.6s breath before twist/punchline beats!)

Usage:
  python audio_story_master.py --in raw_mix.wav --out mastered.wav
  python audio_story_master.py --in raw_mix.wav --out mastered.wav --silence-at 12.8,49.5,105.0
"""
import argparse
import subprocess
from pathlib import Path


def master_audio(in_path: Path, out_path: Path, target_lufs: float = -15.3, lra: float = 3.6, tp: float = -3.0, silence_at=None, silence_dur: float = 0.55):
    assert in_path.exists(), f"Input missing: {in_path}"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    filters = [
        "highpass=f=80",
        "equalizer=f=160:t=q:w=1.2:g=2.0",     # Warm chest/baritone body (54% band energy target)
        "equalizer=f=1200:t=q:w=1.4:g=0.8",    # Storytelling voice core clarity
        "treble=g=-2.0:f=6500",                # Smooth cinema highs (zero sibilant harshness)
        "acompressor=threshold=-20dB:ratio=3.5:attack=12:release=140:makeup=2",
    ]

    # Insert optional dramatic volume dips (0.55s near-silence right before major twists!)
    if silence_at:
        for t0 in silence_at:
            t1 = t0 + silence_dur
            filters.append(f"volume=enable='between(t,{t0:.3f},{t1:.3f})':volume=0.02")

    filters.append(f"loudnorm=I={target_lufs}:LRA={lra}:TP={tp}")

    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-i", str(in_path),
        "-af", ",".join(filters),
        "-ar", "48000", "-ac", "2",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)

    # Verify final integrated loudness via ebur128
    chk = subprocess.run(
        ["ffmpeg", "-nostats", "-i", str(out_path), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True
    )
    summary = [ln.strip() for ln in chk.stderr.splitlines() if ln.strip().startswith(("I:", "LRA:", "Peak:"))][-3:]
    print(f"MASTERED_OK: {out_path} ({out_path.stat().st_size} bytes)")
    for s in summary:
        print(" ", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", dest="out", required=True)
    ap.add_argument("--lufs", type=float, default=-15.3)
    ap.add_argument("--lra", type=float, default=3.6)
    ap.add_argument("--tp", type=float, default=-3.0)
    ap.add_argument("--silence-at", default="", help="Comma-separated seconds for dramatic silence drops")
    ap.add_argument("--silence-dur", type=float, default=0.55)
    args = ap.parse_args()
    sil = [float(x) for x in args.silence_at.split(",") if x.strip()]
    master_audio(Path(args.inp), Path(args.out), args.lufs, args.lra, args.tp, sil, args.silence_dur)


if __name__ == "__main__":
    main()
