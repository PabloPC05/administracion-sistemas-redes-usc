"""Descarga los archivos (PDFs, videos, tgz, rpm) de ASR desde el Campus Virtual.

Usa el flujo confirmado del MCP: preview_inspect_resource -> inspect_resource
(abre UNA vez cada pagina; Moodle registra vista/completion) y despues
descarga cada pluginfile con la misma sesion HTTP.

Uso:
    uv --directory C:/Users/pablo/mcp-usc run python scripts/descargar_originales.py
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

DEST = Path(__file__).resolve().parent.parent / "docs" / "originales"
COURSE_ID = 68322
MAX_BYTES = 100 * 1024 * 1024  # limite de fetch_file
PAUSE_SECONDS = 1.0


def safe_name(text: str) -> str:
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", text).strip().strip(".")
    return cleaned[:150] or "archivo"


async def main() -> int:
    from mcp_usc.service import UscService

    DEST.mkdir(parents=True, exist_ok=True)
    service = UscService()

    states = await service.list_course_contents(COURSE_ID, None, 0, 100)
    modules = list(states["items"])
    if states.get("has_more"):
        extra = await service.list_course_contents(COURSE_ID, None, 100, 100)
        modules.extend(extra["items"])
    modules = [
        item
        for item in modules
        if item.get("module_type") == "resource" and item.get("visible")
    ]
    print(f"modulos resource visibles: {len(modules)}", flush=True)

    manifest: list[dict] = []
    ok = skipped = failed = 0
    for module in modules:
        cmid = module["module_id"]
        try:
            preview = await service.inspect_resource(COURSE_ID, cmid, None)
        except Exception as exc:  # noqa: BLE001
            print(f"[{cmid}] preview fallo: {type(exc).__name__}: {exc}", flush=True)
            failed += 1
            continue
        if not preview.get("allowed", True):
            print(f"[{cmid}] no permitido: {preview.get('reason')}", flush=True)
            skipped += 1
            continue
        try:
            result = await service.inspect_resource(
                COURSE_ID, cmid, preview["confirmation_token"]
            )
        except Exception as exc:  # noqa: BLE001
            print(f"[{cmid}] inspect fallo: {type(exc).__name__}: {exc}", flush=True)
            failed += 1
            continue
        if result.get("outcome") == "unknown":
            print(f"[{cmid}] resultado desconocido (posible redireccion)", flush=True)
            failed += 1
            continue
        for entry in result.get("files", []):
            url = entry.get("source_url") or ""
            base = urlparse(url).path.rsplit("/", 1)[-1] or safe_name(
                str(entry.get("name") or module.get("name"))
            )
            filename = f"{cmid}_{safe_name(base)}"
            target = DEST / filename
            if target.exists():
                print(f"[{cmid}] ya existe: {filename}", flush=True)
                manifest.append({"cmid": cmid, "file": filename, "cached": True})
                ok += 1
                continue
            try:
                content, media, _ = await service._campus().fetch_file(url, MAX_BYTES)
            except Exception as exc:  # noqa: BLE001
                print(f"[{cmid}] descarga fallo ({base}): {type(exc).__name__}: {exc}", flush=True)
                manifest.append({"cmid": cmid, "file": base, "error": str(exc)[:200]})
                failed += 1
                continue
            target.write_bytes(content)
            digest = hashlib.sha256(content).hexdigest()
            print(f"[{cmid}] ok: {filename} ({len(content)} B, {media})", flush=True)
            manifest.append(
                {
                    "cmid": cmid,
                    "module": module.get("name"),
                    "file": filename,
                    "bytes": len(content),
                    "media": media,
                    "sha256": digest,
                    "source_url": url,
                }
            )
            ok += 1
        time.sleep(PAUSE_SECONDS)

    (DEST / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"hecho: ok={ok} omitidos={skipped} fallos={failed}", flush=True)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
