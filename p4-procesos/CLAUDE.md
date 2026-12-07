# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

P4 (gestión de procesos) del repo ASR 2026/27 (público). Sigue también `../AGENTS.md` (fuentes de verdad, reglas duras, playbook). Límite T4: **30-oct 14:00**.

## Qué hay aquí
- No hay código ni build/test/lint: la práctica es ejecutar programas dados en Linux y responder preguntas.
- `README.md`: resumen por apartado y puntos. `notas.md`: runbook, mediciones tomadas y checklist de estado.
- Guion autoritativo: `../docs/extraidos/p4.txt` / `../docs/originales/1765838_practica4.pdf`. Demos: `../docs/originales/1765841_entrega4.4_auto.mp4` y `1765842_entrega4.5_backup.mp4`.
- Errata del `README.md`: dice "psutils", pero `killall` está en **psmisc** (lo correcto está en `notas.md`).

## Entrega (dos partes distintas)
- **4.1–4.3**: un único fichero de **texto plano** con las respuestas. Lo sube el alumno a USC virtual; el agente no entrega nada.
- **4.4–4.5**: demo en clase en `cliente1`. Debe mostrar `dnsdomainname` (= `pablo.pardo.cotos`), la ejecución de `at`, `/var/log/trabajan.log` y lo restaurado con `restore`.

## Binarios: cuál usar en esta máquina
- `../docs/originales/1765839_programas.tgz`: `test1`, `test2`, `test3` x86_64. `test2` está enlazado dinámicamente (necesita un Linux x86_64 real).
- `../docs/originales/1765840_programas_version_para_ARM.tgz`: `programas_arm/test{1,2,3}-arm`, aarch64 estáticos.
- Este host es un Mac **arm64**: ninguno corre en macOS. Usa los `-arm` dentro de una MV Linux arm64. Con ellos cambian los nombres en las órdenes (`killall test1-arm`, `ls -l /proc/$(pgrep test3-arm)/fd`).
- Extraer fuera del repo, p. ej. `T=$(mktemp -d); tar -xzf ../docs/originales/1765840_programas_version_para_ARM.tgz -C "$T"; chmod +x "$T"/programas_arm/*`.

## Mediciones de `notas.md`
Las tomaron en otro equipo (Linux x86_64, 6 núcleos, `PAGESIZE` 4096). Sirven de referencia de comportamiento:
- `test1` crea 2 procesos × 3 hilos y gasta CPU.
- `test2` gasta memoria.
- `test3` ignora SIGINT y tiene sockets en sus fds.

Pero `nproc`, el núcleo de cada proceso, `PAGESIZE` y los bytes por llamada dependen de la máquina. Las respuestas del txt deben salir de las mediciones propias. Aún falta lo de `strace` (syscall dominante de `test2`/`test3`, bytes/páginas por reserva) y 4.4/4.5.

## Trampas
- `ulimit -t 5` solo afecta al shell actual. `(ulimit -t 5; ./test1)` en un subshell evita dejar la terminal limitada.
- `dump` solo hace niveles >0 sobre un **punto de montaje** ext2/3/4. En el cliente, `/home` es partición separada (instalación guiada de P1), así que vale. En el servidor, `/home` es btrfs y no vale.
- `restore -r` restaura en el directorio actual. Por eso el guion pide hacer `cd /root` antes, y lo restaurado aparece bajo `/root`, no en `/home`. Esa es la respuesta a "¿a dónde han ido a parar?".
- La salida de `at` llega por correo local del usuario (`mail`), así que hace falta un MTA en el cliente. Compruébalo antes de la demo.
- La línea de `crontab` necesita salto de línea final.

## Finales de línea
`README.md` y `notas.md` están en CRLF en esta copia (vienen de Windows) y `core.autocrlf` no está puesto en este Mac. Por eso `git status` los marca modificados, aunque `git diff --ignore-cr-at-eol -- .` sale vacío. No commitees ese ruido. Los ficheros nuevos van en LF.

## Commits
Resúmenes cortos en español con prefijo: `P4: …`.
