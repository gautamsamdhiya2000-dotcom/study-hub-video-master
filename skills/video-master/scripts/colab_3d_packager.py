# -*- coding: utf-8 -*-
"""
Self-contained Google Colab 3D Render Packager for study-hub-video-master.
Traces referenced fonts, NASA maps, photos, JS modules, HTML entry, and audio master,
packs a portable .tar.gz bundle, and builds a GPU-ready Colab .ipynb notebook.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import tarfile
from pathlib import Path

REF_PATTERNS = [
    re.compile(r"""url\(\s*['"]?([^'")\s]+)['"]?\s*\)""", re.IGNORECASE),
    re.compile(r"""['"]((?:\.\./)+[^'"\s)]+|(?:\./)?[^'"\s)]+\.(?:js|mjs|css|json|ttf|otf|woff2?|png|jpe?g|webp|svg|glb|gltf))['"]""", re.IGNORECASE),
]


def collect_project_files(root: Path, entry: Path) -> list[Path]:
    entry_dir = entry.parent.resolve()
    root_res = root.resolve()
    collected: set[Path] = set()
    queue: list[Path] = []

    for p in entry_dir.rglob("*"):
        if not p.is_file():
            continue
        rel_parts = p.relative_to(entry_dir).parts
        if any(part in {"preview", "__pycache__", "segs"} for part in rel_parts):
            continue
        if p.name.startswith("render_3d_film") or p.suffix.lower() == ".mp4":
            continue
        collected.add(p.resolve())
        if p.suffix.lower() in {".html", ".htm", ".css", ".js", ".mjs"}:
            queue.append(p.resolve())

    while queue:
        src = queue.pop()
        text = src.read_text(encoding="utf-8", errors="ignore")
        for pat in REF_PATTERNS:
            for match in pat.finditer(text):
                ref = match.group(1) if pat.groups >= 1 else ""
                if not ref or ref.startswith(("http://", "https://", "data:", "#")):
                    continue
                ref_clean = ref.split("?")[0].split("#")[0]
                cand = (src.parent / ref_clean).resolve()
                try:
                    cand.relative_to(root_res)
                except ValueError:
                    continue
                if cand.is_file() and cand not in collected:
                    collected.add(cand)
                    if cand.suffix.lower() in {".html", ".htm", ".css", ".js", ".mjs"}:
                        queue.append(cand)

    return sorted(collected)


def make_code_cell(lines: list[str]) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [ln if ln.endswith("\n") else ln + "\n" for ln in lines],
    }


def make_md_cell(lines: list[str]) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [ln if ln.endswith("\n") else ln + "\n" for ln in lines],
    }


def build_notebook(
    bundle_name: str,
    entry_rel: str,
    audio_rel: str,
    output_name: str,
    duration: float,
    fps: int,
    workers: int,
    preview_times: list[float],
) -> dict:
    cells = [
        make_md_cell([
            f"# Study Hub 3D Animation Colab Renderer — `{output_name}`",
            "",
            "Offloads heavy 3D WebGL / Three.js / Chromium + FFmpeg rendering to **Google Colab GPU** so your local 4-core laptop stays cool and free.",
            "1. Turn on **Runtime -> Change runtime type -> T4 GPU** (or L4).",
            f"2. Upload `{bundle_name}` when Cell 1 prompts (or set `DRIVE_BUNDLE_PATH`).",
            "3. Run Cells 1 -> 5 top to bottom.",
        ]),
        make_code_cell([
            "# Cell 1: Setup Colab dependencies, unlock NVIDIA T4 Hardware WebGL EGL, & extract bundle",
            "import json, os, subprocess, tarfile, shutil",
            "from pathlib import Path",
            "",
            f"BUNDLE_NAME = {json.dumps(bundle_name)}",
            "DRIVE_BUNDLE_PATH = ''  # Optional: e.g. '/content/drive/MyDrive/sindhu_3d_colab_bundle.tar.gz'",
            "WORK_ROOT = Path('/content/project')",
            "WORK_ROOT.mkdir(parents=True, exist_ok=True)",
            "",
            "subprocess.run(['bash', '-lc', 'nvidia-smi || true'])",
            "subprocess.run(['apt-get', '-qq', 'update'], check=True)",
            "subprocess.run(['apt-get', '-qq', 'install', '-y', 'ffmpeg', 'xvfb', 'libegl1', 'libgles2', 'libgl1'], check=True)",
            "subprocess.run(['pip', '-q', 'install', 'playwright'], check=True)",
            "subprocess.run(['python3', '-m', 'playwright', 'install', 'chromium'], check=True)",
            "subprocess.run(['python3', '-m', 'playwright', 'install-deps', 'chromium'], check=True)",
            "if Path('/usr/lib64-nvidia/libEGL_nvidia.so.0').exists():",
            "    os.makedirs('/etc/glvnd/egl_vendor.d', exist_ok=True)",
            "    Path('/etc/glvnd/egl_vendor.d/10_nvidia.json').write_text(json.dumps({'file_format_version': '1.0.0', 'ICD': {'library_path': '/usr/lib64-nvidia/libEGL_nvidia.so.0'}}))",
            "    print('Unlocked NVIDIA Hardware EGL WebGL ICD -> /etc/glvnd/egl_vendor.d/10_nvidia.json')",
            "",
            "bundle_path = Path('/content') / BUNDLE_NAME",
            "if DRIVE_BUNDLE_PATH and Path(DRIVE_BUNDLE_PATH).exists():",
            "    shutil.copy(DRIVE_BUNDLE_PATH, bundle_path)",
            "elif not bundle_path.exists():",
            "    from google.colab import files",
            "    print(f'Please upload {BUNDLE_NAME}...')",
            "    uploaded = files.upload()",
            "    fname = next(iter(uploaded.keys()))",
            "    if fname != BUNDLE_NAME:",
            "        shutil.move(fname, bundle_path)",
            "",
            "with tarfile.open(bundle_path, 'r:gz') as tf:",
            "    tf.extractall(WORK_ROOT)",
            "print('Extracted project files ->', WORK_ROOT)",
        ]),
        make_code_cell([
            "# Cell 2: WebGL GPU self-test + inline preview verification (standalone subprocess avoids asyncio loop error)",
            "import json, subprocess",
            "from pathlib import Path",
            "from IPython.display import display, Image as IPyImage",
            "",
            "WORK_ROOT = Path('/content/project')",
            "SEG_DIR = Path('/content/segs')",
            "SEG_DIR.mkdir(parents=True, exist_ok=True)",
            f"ENTRY_REL = {json.dumps(entry_rel)}",
            f"PREVIEW_TIMES = {json.dumps(preview_times)}",
            "",
            "preview_py = f'''",
            "import functools, http.server, socketserver, threading, os",
            "from pathlib import Path",
            "from playwright.sync_api import sync_playwright",
            "",
            "WORK_ROOT = Path('/content/project')",
            "ENTRY_REL = {ENTRY_REL!r}",
            "PREVIEW_TIMES = {PREVIEW_TIMES!r}",
            "",
            "class SafeHandler(http.server.SimpleHTTPRequestHandler):",
            "    extensions_map = {{**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'application/javascript; charset=utf-8', '.mjs': 'application/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8'}}",
            "    def log_message(self, *a): pass",
            "",
            "class ThreadedServer(socketserver.ThreadingMixIn, http.server.HTTPServer):",
            "    daemon_threads = True",
            "    request_queue_size = 128",
            "",
            "srv = ThreadedServer(('127.0.0.1', 0), functools.partial(SafeHandler, directory=str(WORK_ROOT)))",
            "port = srv.server_address[1]",
            "threading.Thread(target=srv.serve_forever, daemon=True).start()",
            "url = f'http://127.0.0.1:{{port}}/{{ENTRY_REL}}'",
            "args = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox', '--disable-dev-shm-usage', '--headless=new']",
            "prev_dir = WORK_ROOT / 'preview_colab'",
            "prev_dir.mkdir(exist_ok=True)",
            "with sync_playwright() as p:",
            "    b = p.chromium.launch(headless=True, args=args)",
            "    page = b.new_page(viewport={{'width': 1920, 'height': 1080}}, device_scale_factor=1)",
            "    page.goto(url, wait_until='domcontentloaded', timeout=45000)",
            "    page.wait_for_function('() => window.__ready === true', timeout=45000)",
            "    for idx, ts in enumerate(PREVIEW_TIMES):",
            "        page.evaluate(f'window.render({{ts:.3f}})')",
            "        page.screenshot(path=str(prev_dir / f'prev_{{idx}}.jpg'), type='jpeg', quality=90)",
            "    b.close()",
            "print('COLAB_PREVIEW_OK')",
            "'''",
            "Path('/content/_preview_worker.py').write_text(preview_py)",
            "subprocess.run(['python3', '/content/_preview_worker.py'], check=True)",
            "for idx in range(len(PREVIEW_TIMES)):",
            "    display(IPyImage(filename=str(WORK_ROOT / 'preview_colab' / f'prev_{idx}.jpg'), width=760))",
        ]),
        make_code_cell([
            "# Cell 3: Parallel Colab multi-worker JPEG -> FFmpeg render (NVENC if available)",
            "import json, subprocess",
            "from pathlib import Path",
            "",
            f"FPS = {fps}",
            f"DURATION = {duration}",
            f"WORKERS = {workers}",
            "",
            "render_py = f'''",
            "import functools, glob, http.server, math, multiprocessing as mp, os, socketserver, subprocess, threading, time",
            "from pathlib import Path",
            "from playwright.sync_api import sync_playwright",
            "",
            "os.environ['LD_LIBRARY_PATH'] = '/usr/lib64-nvidia:' + os.environ.get('LD_LIBRARY_PATH', '')",
            "WORK_ROOT = Path('/content/project')",
            "SEG_DIR = Path('/content/segs')",
            "SEG_DIR.mkdir(parents=True, exist_ok=True)",
            "ENTRY_REL = {ENTRY_REL!r}",
            "FPS = {FPS}",
            "TOTAL_FRAMES = int(round({DURATION} * FPS))",
            "WORKERS = min({WORKERS}, max(2, os.cpu_count() or 2))",
            "CHROME_C = sorted(glob.glob('/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome'))",
            "HAS_T4_EGL = bool(CHROME_C) and Path('/etc/glvnd/egl_vendor.d/10_nvidia.json').exists()",
            "CHROME_BIN = CHROME_C[-1] if HAS_T4_EGL else None",
            "ARGS = ['--use-gl=angle', '--use-angle=gl-egl' if HAS_T4_EGL else '--use-angle=swiftshader', '--enable-webgl' if HAS_T4_EGL else '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox', '--disable-dev-shm-usage', '--headless=new']",
            "",
            "class SafeHandler(http.server.SimpleHTTPRequestHandler):",
            "    extensions_map = {{**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'application/javascript; charset=utf-8', '.mjs': 'application/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8'}}",
            "    def log_message(self, *a): pass",
            "",
            "class ThreadedServer(socketserver.ThreadingMixIn, http.server.HTTPServer):",
            "    daemon_threads = True",
            "    request_queue_size = 128",
            "",
            "enc_out = subprocess.run(['ffmpeg', '-hide_banner', '-encoders'], capture_output=True, text=True).stdout",
            "HAS_NVENC = 'h264_nvenc' in enc_out and subprocess.run(['nvidia-smi'], capture_output=True).returncode == 0",
            "",
            "def render_seg(task):",
            "    wid, s, e, url, seg_path = task",
            "    if seg_path.exists() and seg_path.stat().st_size > 20000:",
            "        return str(seg_path)",
            "    vcodec = ['-c:v', 'h264_nvenc', '-preset', 'p5', '-cq', '18'] if HAS_NVENC else ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17']",
            "    cmd = ['ffmpeg', '-y', '-f', 'image2pipe', '-vcodec', 'mjpeg', '-framerate', str(FPS), '-i', '-', *vcodec, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-r', str(FPS), str(seg_path)]",
            "    ff_log = open(f'/content/ffmpeg_{{wid}}.log', 'w')",
            "    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=ff_log)",
            "    t0 = time.time(); cnt = e - s",
            "    with sync_playwright() as p:",
            "        launch_kw = {{'headless': True, 'args': ARGS}}",
            "        if CHROME_BIN: launch_kw['executable_path'] = CHROME_BIN",
            "        b = p.chromium.launch(**launch_kw)",
            "        page = b.new_page(viewport={{'width': 1920, 'height': 1080}}, device_scale_factor=1)",
            "        page.goto(url, wait_until='domcontentloaded', timeout=90000)",
            "        page.wait_for_function('() => window.__ready === true', timeout=90000)",
            "        for i, f in enumerate(range(s, e)):",
            "            page.evaluate(f'window.render({{f / FPS:.4f}})')",
            "            proc.stdin.write(page.screenshot(type='jpeg', quality=95))",
            "            if (i + 1) % 200 == 0 or (i + 1) == cnt:",
            "                rate = (i + 1) / max(0.01, time.time() - t0)",
            "                print(f'[w{{wid}}] {{i+1}}/{{cnt}} ({{rate:.2f}} fps, ETA {{(cnt-i-1)/rate/60:.1f}}m)', flush=True)",
            "        b.close()",
            "    proc.stdin.close()",
            "    ff_log.close()",
            "    if proc.wait() != 0:",
            "        raise RuntimeError(open(f'/content/ffmpeg_{{wid}}.log').read()[-1000:])",
            "    return str(seg_path)",
            "",
            "if __name__ == '__main__':",
            "    srv = ThreadedServer(('127.0.0.1', 0), functools.partial(SafeHandler, directory=str(WORK_ROOT)))",
            "    port = srv.server_address[1]",
            "    threading.Thread(target=srv.serve_forever, daemon=True).start()",
            "    url = f'http://127.0.0.1:{{port}}/{{ENTRY_REL}}'",
            "    step = math.ceil(TOTAL_FRAMES / WORKERS)",
            "    tasks = [(wi, wi*step, min(TOTAL_FRAMES, (wi+1)*step), url, SEG_DIR / f'seg_{{wi:02d}}.mp4') for wi in range(WORKERS) if wi*step < TOTAL_FRAMES]",
            "    print('Encoder:', 'h264_nvenc (GPU)' if HAS_NVENC else 'libx264', '| Workers:', len(tasks))",
            "    with mp.get_context('spawn').Pool(processes=len(tasks)) as pool:",
            "        print('Segments ready:', pool.map(render_seg, tasks))",
            "'''",
            "Path('/content/_render_worker.py').write_text(render_py)",
            "subprocess.run(['python3', '/content/_render_worker.py'], check=True)",
        ]),
        make_code_cell([
            "# Cell 4: Concatenate segments, mux master audio, verify & QA sheet",
            "import subprocess",
            "from pathlib import Path",
            "from IPython.display import display, Image as IPyImage",
            "",
            f"AUDIO_PATH = WORK_ROOT / {json.dumps(audio_rel)}",
            f"FINAL_OUT = Path('/content') / {json.dumps(output_name)}",
            "concat_txt = SEG_DIR / 'concat.txt'",
            "concat_txt.write_text('\\n'.join(f\"file '{p}'\" for p in sorted(str(x) for x in SEG_DIR.glob('seg_*.mp4'))))",
            "",
            "subprocess.run([",
            "    'ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', str(concat_txt),",
            "    '-i', str(AUDIO_PATH), '-map', '0:v:0', '-map', '1:a:0',",
            "    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2',",
            "    '-movflags', '+faststart', '-shortest', str(FINAL_OUT)",
            "], check=True)",
            "",
            "print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-show_streams', '-of', 'compact', str(FINAL_OUT)], capture_output=True, text=True, check=True).stdout)",
            "qa_sheet = '/content/qa_contact_sheet.jpg'",
            f"subprocess.run(['ffmpeg', '-y', '-i', str(FINAL_OUT), '-vf', \"select='not(mod(n\\\\,{max(1, int(round(duration*fps))//12)}))',scale=640:360,tile=4x3\", '-frames:v', '1', qa_sheet], check=True)",
            "display(IPyImage(filename=qa_sheet, width=960))",
        ]),
        make_code_cell([
            "# Cell 5: Download finished 3D film MP4 to local computer",
            "from google.colab import files",
            "files.download(str(FINAL_OUT))",
        ]),
    ]
    return {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
            "accelerator": "GPU",
        },
        "cells": cells,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Bundle 3D web/HTML diorama project + Colab GPU .ipynb renderer.")
    ap.add_argument("--root", required=True, help="Project root directory")
    ap.add_argument("--entry", required=True, help="Relative path to HTML entry inside root (e.g. work/sindhu_3d_film/index.html)")
    ap.add_argument("--audio", required=True, help="Path to master audio file")
    ap.add_argument("--duration", type=float, required=True, help="Timeline duration in seconds")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--prefix", default="project_3d", help="Output filename prefix")
    ap.add_argument("--output-name", default="OUTPUT_3D_FINAL.mp4")
    ap.add_argument("--out-dir", required=True, help="Directory to write bundle tar.gz and .ipynb")
    ap.add_argument("--preview-times", default="6.5,78.8,155.5,191.0", help="Comma-separated timestamps for inline Colab QA")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    entry = (root / args.entry).resolve()
    audio = Path(args.audio).resolve()
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    if not entry.is_file():
        raise SystemExit(f"Entry HTML not found: {entry}")
    if not audio.is_file():
        raise SystemExit(f"Audio file not found: {audio}")

    files = collect_project_files(root, entry)
    bundle_name = f"{args.prefix}_colab_bundle.tar.gz"
    bundle_path = out_dir / bundle_name
    audio_rel = f"audio/{audio.name}"

    with tarfile.open(bundle_path, "w:gz") as tf:
        for f in files:
            tf.add(f, arcname=f.relative_to(root).as_posix())
        tf.add(audio, arcname=audio_rel)

    preview_list = [float(x.strip()) for x in args.preview_times.split(",") if x.strip()]
    nb = build_notebook(
        bundle_name=bundle_name,
        entry_rel=Path(args.entry).as_posix(),
        audio_rel=audio_rel,
        output_name=args.output_name,
        duration=args.duration,
        fps=args.fps,
        workers=args.workers,
        preview_times=preview_list,
    )
    nb_path = out_dir / f"{args.prefix}_Colab_3D_Render.ipynb"
    nb_path.write_text(json.dumps(nb, indent=2, ensure_ascii=False), encoding="utf-8")

    print(json.dumps({
        "bundle_path": str(bundle_path),
        "bundle_mb": round(bundle_path.stat().st_size / (1024 * 1024), 2),
        "file_count": len(files) + 1,
        "notebook_path": str(nb_path),
    }, indent=2))


if __name__ == "__main__":
    main()
