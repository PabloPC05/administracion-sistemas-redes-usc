# AGENTS.md — ASR 2026/27 (USC G4012322)

Solo trabajo propio para 8 prácticas. Repo **público** desde el 2026-12-07 (`PabloPC05/administracion-sistemas-redes-usc`): todo lo que se suba lo ve cualquiera. Resumen de todo en `README.md`; plan inicial en `docs/objetivo.md`.

## Source of truth (en este orden)
1. Guion de cada práctica: `docs/extraidos/pN.txt` (texto) + PDF en `docs/originales/17658XX_practicaN.pdf`.
2. Vídeos ejemplo `docs/originales/entrega*` / `p*` — mandan sobre cualquier resumen.
3. Campus `https://cv.usc.es/course/view.php?id=68322` — el contenido cambia; si un `.md` contradice al Campus/guion, gana el guion. Nota: `README.md` aún dice "Fedora 43" en prerrequisitos, pero los guiones verificados piden **Debian 13.6.0 Trixie amd64 netinst** — fiarse de `docs/prerrequisitos.md` + guiones.
4. Detalle operativo por práctica: `pN-*/README.md`.

## Qué comando o herramienta usar (en este orden; regla del alumno)
1. Lo que el guion indica explícitamente (p. ej. en P6: grupo exclusivo de `argparse`, `pwd`, `grp`, `passlib`).
2. Si el guion no dice cómo, lo que enseñan los apuntes: `docs/originales/1765810_Apuntes_de_Administracion_De_Sistemas_Y_Redes.pdf` (`pdftotext -layout` para buscar en él).
3. Solo si el enunciado exige algo que no explican ni el guion ni los apuntes, otros recursos (y decirlo).
Además, la implementación debe quedar igual que la del profesor (mensajes, permisos, formato de salida, vídeos y ficheros de referencia) en todo lo que pueda serlo; solo cambian los datos personales.

## Layout
- `p1-instalacion-sistema/` … `p8-servicios/`: un `README.md` operativo cada una; futuros `notas.md` + scripts van ahí.
- `docs/originales/` (43 recursos versionados + `manifest.json` SHA-256), `docs/extraidos/pN.txt`, `docs/transcripciones/` y `entregas/`: se versionan, leer directamente.
- ISOs y discos de MV (`.iso/.vdi/.vmdk/.qcow2/.ova`, `*.utm/`, `Snapshots/`), las grabaciones de audio de clase (`p7-redes/grabaciones-clase/`, voces de terceros) y los registros de `scripts/`: NO se versionan (ver `.gitignore`). Las MVs están en la Release `maquinas-virtuales` del repo.
- `scripts/`: solo dos — `descargar_originales.py`, `transcribir_videos.py` (+ `requirements-transcribe.txt`).

## Playbook por práctica (orden P1→P8; P7 clona `cliente1`, P8 exige red de P7)
1. Leer `docs/extraidos/pN.txt` + `pN-*/README.md`.
2. Transcribir vídeos solo si falta detalle visual (salida en `docs/transcripciones/`).
3. Implementar en MV (cliente/servidor) o scripts en `pN-*/`; validar con `diff` contra salidas esperadas del guion.
4. Anotar comandos ejecutados + salidas en `pN-*/notas.md`; snapshot/backup antes y después.

## Comandos (no hay build/test/lint)
```bash
# Transcribir una práctica (small recomendado; tiny = solo humo, medium si small no basta)
uv run --with faster-whisper --no-project python scripts/transcribir_videos.py --filter p1 --model small
uv run --with faster-whisper --no-project python scripts/transcribir_videos.py --filter entrega3 --model small
# Prueba rápida 30 s:
uv run --with faster-whisper --no-project python scripts/transcribir_videos.py --filter "1765814_p1.1" --sample-seconds 30 --model tiny
# Alternativa venv fijo: ver scripts/requirements-transcribe.txt. Requiere ffmpeg en PATH + red (1ª vez descarga modelo).
```
- Re-descarga Campus: `uv --directory C:/Users/pablo/mcp-usc run python scripts/descargar_originales.py` — requiere el MCP `mcp-usc` y esa ruta Windows; en otra máquina adaptar `--directory`. No re-descargar sin necesidad (43/43 ya están).

## Reglas duras
- **El agente nunca entrega nada al Campus**: no envía tareas, foros ni cuestionarios. Las entregas las hace el alumno, en clase/en directo muchas veces.
- **Individual + antiplagio**: datos propios (dominio, usuario, VG LVM) en todo. P3 tiene detección automática (este curso + anteriores) = suspenso. Las prácticas se publicaron cuando ya estaban entregadas, por decisión del alumno.
- **Nada de credenciales reales** en el repo. Las únicas contraseñas publicadas son las de prácticas de las MVs (en `README.md`), que no se usan en ningún otro sitio. Nada de datos personales (DNI, teléfono, correo, dirección).
- Entornos: VirtualBox asumido (snapshots, Export to OCI, port forwarding, Internal Network). Proxy USC `http://proxy2.usc.es:8080/` solo en red cableada USC. Docker/Hyper-V rompe VirtualBox (`bcdedit /set hypervisorlaunchtype off`).
- P3: entrega `.tar.gz` plano con `ej1.sh,ej2.sh,ej3.py,ej4.py` (sin subdirectorios); solo en 3.2 valen ficheros temporales.
