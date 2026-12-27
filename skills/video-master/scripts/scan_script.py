# -*- coding: utf-8 -*-
"""
Script & Media Scanner for study-hub-video-master.
Reads any script/text/PDF/SRT/JSON or media path, detects language, format, archetype,
recommended local skills, easing config, Google Colab GPU offload flags, and safe worker count.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

MEDIA_EXTS = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".mp4", ".mov", ".mkv", ".webm"}

ARCHETYPE_RULES = [
    ("podcast_viral_cut", ("podcast", "interview", "samvad", "clip", "hooks", "reel from long")),
    ("map_3d_reel", ("map", "naksha", "district", "jila", "state", "border", "geojson", "three.js", "3d map", "jharkhand", "bihar", "india map")),
    ("hindi_chapter_3d_diorama", ("chapter", "adhyaya", "quiz", "pyq", "jpsc", "upsc", "ssc", "mcq", "history", "sabhyata", "exam", "revision", "outro", "diorama", "3d animation", "documentary")),
    ("archive_collage_reel", ("archive", "arquivo", "collage", "colagem", "newspaper", "document", "manuscript", "historical", "crt")),
    ("editorial_vox_reel", ("vox", "explainer", "explicador", "infographic", "chart", "timeline", "short")),
    ("talking_head_edit", ("talking head", "vlog", "cut silences", "retakes", "raw footage", "b-roll")),
    ("illustrated_story_reel", ("frame 1", "character", "cartoon", "pixar", "story", "kahani", "scene")),
]


def read_pdf_text(path: Path) -> tuple[str, str]:
    """Extract text from PDF using available local tools without heavy dependencies."""
    for mod in ("fitz", "pypdf", "PyPDF2"):
        try:
            if mod == "fitz":
                import fitz  # type: ignore
                doc = fitz.open(str(path))
                return "\n".join(page.get_text() for page in doc), "pymupdf"
            pkg = __import__(mod)
            reader = pkg.PdfReader(str(path))
            return "\n".join((p.extract_text() or "") for p in reader.pages), mod
        except Exception:
            continue
    try:
        res = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True, timeout=15)
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout, "pdftotext"
    except Exception:
        pass
    return "", "pdf_unparsed_install_pypdf_or_pass_text"


def probe_media(path: Path) -> dict[str, Any]:
    """Return lightweight media duration and stream info via ffprobe."""
    try:
        cmd = [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration:stream=codec_type,width,height,codec_name",
            "-of", "json", str(path),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        if res.returncode == 0 and res.stdout.strip():
            data = json.loads(res.stdout)
            streams = data.get("streams", [])
            v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
            dur = float(data.get("format", {}).get("duration") or 0.0)
            return {
                "duration_sec": round(dur, 2),
                "has_video": v_stream is not None,
                "width": v_stream.get("width") if v_stream else None,
                "height": v_stream.get("height") if v_stream else None,
            }
    except Exception:
        pass
    return {}


def load_input(input_path: str | None, inline_text: str | None) -> tuple[str, dict[str, Any], str]:
    """Load script text or media metadata from path or inline text."""
    if inline_text:
        return inline_text, {}, "inline_text"
    if not input_path:
        raise SystemExit("Provide either --input <file> or --text <string>.")
    p = Path(input_path).expanduser()
    if not p.exists():
        raise SystemExit(f"Input file not found: {p}")
    ext = p.suffix.lower()
    if ext in MEDIA_EXTS:
        meta = probe_media(p)
        return p.stem.replace("_", " "), meta, f"media:{ext.lstrip('.')}"
    if ext == ".pdf":
        text, method = read_pdf_text(p)
        return text, {"pdf_extractor": method}, f"pdf:{method}"
    raw = p.read_text(encoding="utf-8", errors="replace")
    if ext == ".json":
        try:
            obj = json.loads(raw)
            if isinstance(obj, dict) and "text" in obj:
                raw = str(obj["text"])
        except Exception:
            pass
    return raw, {}, f"text:{ext.lstrip('.') or 'txt'}"


def detect_language(text: str) -> dict[str, Any]:
    deva = len(re.findall(r"[\u0900-\u097F]", text))
    latin = len(re.findall(r"[A-Za-z]", text))
    total = max(1, deva + latin)
    deva_ratio = round(deva / total, 3)
    if deva_ratio >= 0.25:
        lang = "hi_devanagari"
    elif deva > 0:
        lang = "hinglish_mixed"
    else:
        lang = "en_or_hinglish"
    return {
        "language": lang,
        "devanagari_chars": deva,
        "latin_chars": latin,
        "devanagari_ratio": deva_ratio,
        "requires_chromium_shaping": deva > 0,
    }


def classify_archetype(text: str, media_meta: dict[str, Any], aspect_override: str | None) -> str:
    low = text.lower()
    if media_meta.get("has_video") and (media_meta.get("duration_sec", 0) > 120):
        return "podcast_viral_cut"
    scores = {name: sum(1 for kw in kws if kw in low) for name, kws in ARCHETYPE_RULES}
    best = max(scores, key=lambda k: scores[k])
    if scores[best] > 0:
        return best
    if aspect_override == "9:16":
        return "editorial_vox_reel"
    return "explainer_general"


def route_plan(archetype: str, lang_info: dict[str, Any], words: int, media_meta: dict[str, Any],
               text: str, aspect_override: str | None) -> dict[str, Any]:
    """Map script features onto installed local skills + Colab GPU offload."""
    low = text.lower()
    est_sec = media_meta.get("duration_sec") or round(words / (2.2 if lang_info["requires_chromium_shaping"] else 2.5), 1)

    is_short = (
        aspect_override == "9:16"
        or archetype in {"podcast_viral_cut", "map_3d_reel", "archive_collage_reel", "editorial_vox_reel", "illustrated_story_reel"}
        or ("reel" in low or "short" in low or "9:16" in low or "1080x1920" in low)
    )
    aspect = aspect_override or ("9:16" if is_short else "16:9")

    needs_3d_animation = (
        archetype in {"hindi_chapter_3d_diorama", "map_3d_reel"}
        or any(k in low for k in ("3d", "three.js", "webgl", "diorama", "blender", "animation", "professor of how", "cinematic 3d"))
    )
    needs_blender = any(k in low for k in ("blender", "3d model", "3d statue", "sculpture", "turntable", "3d bust"))
    needs_musicgen = any(k in low for k in ("musicgen", "generate music", "ai bgm", "compose background"))
    needs_resolve = any(k in low for k in ("resolve", "davinci", "cdl", "color grade", "drp"))

    routes: dict[str, list[str]] = {
        "podcast_viral_cut": ["edit-labs-ai:corte-viral", "video-use"],
        "map_3d_reel": ["video-master (Three.js GeoJSON template)", "edit-labs-ai:motion-vox"],
        "hindi_chapter_3d_diorama": [
            "video-master:diorama-3d (Three.js Spotlight Diorama + Holo Actors + NASA Bright Map)",
            "video-master (Archival Highlight Sweeps + Stamp Slams)",
            "resolve-free-mcp",
        ],
        "archive_collage_reel": ["edit-labs-ai:motion-arquivo", "edit-labs-ai:colagem-historia"],
        "editorial_vox_reel": ["edit-labs-ai:motion-vox", "edit-labs-ai:explicador-vox", "hyperframes"],
        "talking_head_edit": ["video-use", "video-editing"],
        "illustrated_story_reel": ["video-master (VO-envelope Playwright 2.5D)", "edit-labs-ai:motion-vox"],
        "explainer_general": ["hyperframes", "explainer-video"],
    }

    if lang_info["requires_chromium_shaping"] and archetype == "explainer_general":
        recommended = [
            "video-master:diorama-3d (Three.js Studio Diorama + Chromium Devanagari)",
            "explainer-video",
        ]
    else:
        recommended = routes.get(archetype, ["hyperframes"])

    if needs_resolve and "resolve-free-mcp" not in recommended:
        recommended.append("resolve-free-mcp")

    cpus = os.cpu_count() or 4
    safe_workers = min(4, max(2, cpus // 2))

    return {
        "word_count": words,
        "estimated_duration_sec": est_sec,
        "aspect_ratio": aspect,
        "resolution": "1080x1920" if aspect == "9:16" else "1920x1080",
        "fps": 30,
        "archetype": archetype,
        "language": lang_info,
        "recommended_skills": recommended,
        "motion_preset": {
            "style": "cinematic_3d_diorama",
            "visual_grammar": "studio_spotlight_diorama + holo_cyan_gold_3d_actors + bright_nasa_map + archival_sweeps",
            "easing": "cubic-bezier(0.82, 0, 0.3, 1)",
            "hero_duration_sec": 1.0,
            "stagger_min_sec": 0.55,
            "clear_will_change_on_settle": True,
        },
        "colab_offload": {
            "recommended": needs_3d_animation or needs_blender or needs_musicgen,
            "threejs_webgl_3d": needs_3d_animation,
            "blender_3d": needs_blender,
            "musicgen_bgm": needs_musicgen,
            "mcp_server": "colab-mcp",
            "fallback_packager": "scripts/colab_3d_packager.py",
        },
        "resource_guardrails": {
            "render_workers": safe_workers,
            "ffmpeg_threads_per_worker": 2,
            "frame_pipe": "jpeg_q95_to_libx264_yuv420p_bt709",
            "cleanup_temp_segments_after_mux": True,
        },
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Scan a script, PDF, or media file and output production plan JSON.")
    ap.add_argument("--input", "-i", help="Path to script (.txt/.md/.pdf/.srt/.json) or media (.mp3/.mp4/.wav)")
    ap.add_argument("--text", "-t", help="Inline script or topic text")
    ap.add_argument("--aspect", choices=["16:9", "9:16"], help="Force target aspect ratio")
    args = ap.parse_args()

    text, media_meta, source_kind = load_input(args.input, args.text)
    words = len(re.findall(r"\S+", text))
    lang_info = detect_language(text)
    archetype = classify_archetype(text, media_meta, args.aspect)
    plan = route_plan(archetype, lang_info, words, media_meta, text, args.aspect)
    plan["source_kind"] = source_kind
    if media_meta:
        plan["media_meta"] = media_meta
    print(json.dumps(plan, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
