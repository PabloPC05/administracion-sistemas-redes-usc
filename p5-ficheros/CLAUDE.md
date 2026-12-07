# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

P5 (gestión de ficheros: `find` + LVM/LUKS) del repo ASR 2026/27 (público). Sigue también `../AGENTS.md` (fuentes de verdad, reglas duras, playbook). Límite T5: **11-nov 19:30**.

## Qué hay aquí
- No hay código ni build/test/lint. Solo `README.md` (resumen por apartado y puntos) y `notas.md` (runbook 5.1–5.5 y checklist de estado).
- Guion autoritativo: `../docs/extraidos/p5.txt` / `../docs/originales/1765844_practica5.pdf`. Datos de 5.1: `../docs/originales/1765845_pruebas.tgz`. Demo de referencia: `../docs/originales/1765846_entrega5.5_lvm.mp4`.
- Errata del `README.md`: en 5.1.4 sugiere `-not -path …/mal/*`, pero el guion exige `-print`; lo correcto es la forma con `-prune … -print` de `notas.md`.

## Entrega (dos partes distintas)
- **5.1**: fichero de **texto plano** con los 5 comandos `find`. Aún no existe; sale de la lista de `notas.md`. Lo sube el alumno; el agente no entrega nada.
- **5.2–5.5**: demo en clase en la MV **servidor** (su último uso; snapshot antes). Mostrar arranque pidiendo **una sola** clave (la de `/`) y `pvs`, `vgs`, `lvs`, `ls /dev/mapper`, `free`, `df -h`. Lo esperado está al final de la sección 5.5 de `notas.md`.

## Validar 5.1 (también funciona en este Mac con el `find` BSD)
```bash
T=$(mktemp -d); tar -zxpf ../docs/originales/1765845_pruebas.tgz -C "$T"; cd "$T"   # -p preserva permisos: imprescindible
find pruebas -perm 567                       # pruebas/permisos/fich567.txt
find pruebas -perm -067 | wc -l              # 16
find pruebas \( -type f -iname '*.txt' -size +9c \) -o \( -type d -name '*.bak' \)   # fich.TXT, dir.bak
find pruebas -path '*mal*' -prune -o -type f -name '*.tex' -print                    # 2.tex, 3.tex
find pruebas -type f -mtime +365 -exec cp {} pruebas/antiguos \;                      # hace_un_ano.txt
```
- Ejecutar desde el directorio que contiene `pruebas`, sin entrar en él (lo pide el guion).
- "≥ 10 bytes" es `-size +9c`: `+10c` dejaría fuera un fichero de 10 bytes justos.
- El guion escribe `hace un ano.txt`; en disco es `hace_un_ano.txt`.

## LVM en el servidor: datos y trampas
- VG `pablo_pardo_cotos` (datos propios, antiplagio). Mapeo: `/dev/mapper/pablo_pardo_cotos-<vol>` → cifrado `…-<vol>_crypt`.
- Estado de partida que asume el guion: `/tmp` 25 GB ext3 **sin cifrar**; `/var` 40 GB XFS cifrado; `/home` 30 GB btrfs cifrado; swap cifrada con clave aleatoria.
- 5.2: `swapvol2` con cifrado **plain** (no LUKS) y clave de `/dev/urandom`, igual que la swap existente. Copia el formato de sus líneas en `crypttab`/`fstab`.
- 5.3: `cryptsetup luksFormat` borra `/tmp`. **No** uses `dd` para borrar: el disco dinámico de VirtualBox crecería. Comenta antes la línea de `/tmp` en `fstab` y reinicia, o el volumen dará "en uso". Al final, `chmod 1777 /tmp`. Si `mount /tmp` falla, vuelve a comentar la línea antes de reiniciar: si no, puede no arrancar.
- 5.4: el orden es LV → `cryptsetup resize` (sin tamaño) → fs. XFS con `fsadm resize`. btrfs con `btrfs filesystem resize max /home/`, literal como en el guion (con barra final). Tras `/home` el VG debe quedar sin espacio libre (`vgs`).
- 5.5: `/etc/keys` en 700 root y ficheros en 400 root. `luksAddKey` sin borrar la clave antigua; comprobar con `luksDump`. `crypttab` apunta a los ficheros de clave. Las claves y los keyfiles **nunca** van al repo.

## Finales de línea
`README.md` y `notas.md` están en CRLF en esta copia (vienen de Windows) y `core.autocrlf` no está puesto en este Mac. Por eso `git status` los marca modificados, aunque `git diff --ignore-cr-at-eol -- .` sale vacío. No commitees ese ruido. Los ficheros nuevos van en LF.

## Commits
Resúmenes cortos en español con prefijo: `P5: …`.
