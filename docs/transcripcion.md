# Transcripción de vídeos .mp4 — pipeline preparado y validado

Objetivo: seguir los vídeos `p*.mp4` y `entrega*.mp4` sin verlos enteros cada vez, generando notas de pasos.

## Uso (script del repo, entorno aislado vía uv, nada que instalar a mano)

```powershell
# Prueba rápida (30 s, modelo tiny, ya validada el 2026-09-07)
uv run --with faster-whisper --no-project python scripts/transcribir_videos.py --filter "1765814_p1.1" --sample-seconds 30 --model tiny

# Una práctica entera (recomendado: small; medium si la calidad no basta)
uv run --with faster-whisper --no-project python scripts/transcribir_videos.py --filter p1 --model small
uv run --with faster-whisper --no-project python scripts/transcribir_videos.py --filter entrega3 --model small
```

Opciones: `--filter` (subcadena, p. ej. `ldap`, `p8`), `--model tiny|base|small|medium`,
`--language es`, `--overwrite`. Salida en `docs/transcripciones/` (`.txt` con
marcas de tiempo + `.srt` + `manifest.json`), versionada junto a los vídeos originales.
Alternativa con venv fijo: ver `scripts/requirements-transcribe.txt`.

## Notas

- `tiny` solo vale como prueba de humo (transcribe con errores); para trabajar usar `small` o `medium` en CPU.
- Requiere `ffmpeg` en PATH (ya instalado) y red la primera vez (descarga del modelo a la caché de HuggingFace).
