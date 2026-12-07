"""Transcribe los videos .mp4 del Campus a .txt/.srt para estudiarlos por texto.

Pipeline local y privado (nada se sube a servicios externos):
  video.mp4 --ffmpeg--> 16kHz mono wav --faster-whisper--> .txt + .srt

Requiere: ffmpeg en PATH y faster-whisper (ver requirements-transcribe.txt).

Ejemplos:
  # Prueba rapida: 30 s del primer video con el modelo tiny
  uv run --with faster-whisper --no-project python scripts/transcribir_videos.py --sample-seconds 30 --model tiny

  #Todo P1 con el modelo small
  uv run --with faster-whisper --no-project python scripts/transcribir_videos.py --filter p1 --model small

  #Todo (puede tardar horas en CPU; mejor por practicas)
  uv run --with faster-whisper --no-project python scripts/transcribir_videos.py --model medium
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VIDEO_DIR = ROOT / "docs" / "originales"
OUT_DIR = ROOT / "docs" / "transcripciones"


def run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"fallo {' '.join(cmd[:3])}: {proc.stderr[-500:]}")


def to_srt_timestamp(seconds: float) -> str:
    hours, rest = divmod(max(0.0, seconds), 3600)
    minutes, rest = divmod(rest, 60)
    secs, millis = divmod(rest, 1)
    return f"{int(hours):02d}:{int(minutes):02d}:{int(secs):02d},{int(millis * 1000):03d}"


def transcribe_one(video: Path, out_dir: Path, model_name: str, language: str,
                   sample_seconds: int | None, overwrite: bool) -> dict:
    stem = video.stem
    txt_path = out_dir / f"{stem}.txt"
    srt_path = out_dir / f"{stem}.srt"
    if txt_path.exists() and srt_path.exists() and not overwrite:
        return {"video": video.name, "status": "ya-existia"}
    from faster_whisper import WhisperModel

    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    with tempfile.TemporaryDirectory() as tmp:
        wav = str(Path(tmp) / "audio.wav")
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(video),
               "-vn", "-ar", "16000", "-ac", "1"]
        if sample_seconds:
            cmd += ["-t", str(sample_seconds)]
        cmd.append(wav)
        run(cmd)
        segments, info = model.transcribe(wav, language=language, beam_size=5)
        lines, srt = [], []
        for i, seg in enumerate(segments, 1):
            text = seg.text.strip()
            lines.append(f"[{to_srt_timestamp(seg.start)[:-4]}] {text}")
            srt.append(f"{i}\n{to_srt_timestamp(seg.start)} --> {to_srt_timestamp(seg.end)}\n{text}\n")
    txt_path.write_text(
        f"# {video.name} (idioma detectado: {info.language}, p={info.language_probability:.2f})\n\n"
        + "\n".join(lines) + "\n", encoding="utf-8")
    srt_path.write_text("\n".join(srt), encoding="utf-8")
    return {"video": video.name, "status": "ok", "segmentos": len(lines)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--videos", default=str(VIDEO_DIR / "*.mp4"))
    parser.add_argument("--out", default=str(OUT_DIR))
    parser.add_argument("--model", default="base")
    parser.add_argument("--language", default="es")
    parser.add_argument("--filter", default="",
                        help="subcadena del nombre (p. ej. p1, entrega3, ldap)")
    parser.add_argument("--sample-seconds", type=int, default=None)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    videos = sorted(Path(p) for p in glob.glob(args.videos))
    if args.filter:
        videos = [v for v in videos if args.filter in v.stem]
    if not videos:
        print("sin videos coincidentes", flush=True)
        return 1
    print(f"videos: {len(videos)}, modelo: {args.model}", flush=True)
    results = []
    for video in videos:
        try:
            res = transcribe_one(video, out_dir, args.model, args.language,
                                 args.sample_seconds, args.overwrite)
        except Exception as exc:  # noqa: BLE001
            res = {"video": video.name, "status": f"error: {type(exc).__name__}: {str(exc)[:200]}"}
        print(f"- {res['video']}: {res['status']}", flush=True)
        results.append(res)
    with open(out_dir / "manifest.json", "w", encoding="utf-8") as handle:
        json.dump(results, handle, ensure_ascii=False, indent=2)
    errors = sum(1 for r in results if r["status"].startswith("error"))
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
