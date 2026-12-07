# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

P3 (programación de scripts) del repo ASR 2026/27 (público). Sigue también `../AGENTS.md` (fuentes de verdad, reglas duras, playbook). Límite T3: **25-oct 23:59**.

## Qué hay aquí
- `ej1.sh` … `ej4.py`: los cuatro scripts de entrega, ya terminados y validados (ver `notas.md`: estado, validación y pendientes).
- `README.md`: resumen de requisitos por ejercicio; `notas.md`: evidencias y checklist.
- `practica3.pdf` (sin versionar) es copia local del guion; el autoritativo es `../docs/extraidos/p3.txt` / `../docs/originales/1765831_practica3.pdf`.
- Datos de prueba: `../docs/originales/1765832_pruebas.tar.gz` (dirs `ej1..ej4`). El guion y los vídeos dicen `ej5`/`ej5.py` para contraseñas: errata, es `ej4`.

## Restricciones del guion que el código debe respetar
- Nombres exactos `ej1.sh, ej2.sh, ej3.py, ej4.py`; Python 3 con primera línea `#!/usr/bin/env python3`.
- ej1: solo `sed`, usado como `ls *.epub | ./ej1.sh | bash` (emite órdenes `mv`, no renombra él mismo).
- ej2: el **único** ejercicio con ficheros temporales; en los demás, datos en variables. Usar cat/sed/awk (+`comm` sobre entradas ordenadas, que es la "ayuda" del guion).
- ej3: al menos una función; argumento posicional con `argparse`; salida `<línea original> SI|NO`.
- ej4: `argparse` con `-g`/`-c` en **grupo mutuamente exclusivo**, `-f` (salida en `-g`, entrada en `-c`), sin argumentos genera una; generar 8–12 caracteres y descartar inválidas; funciones y comentarios obligatorios. Solo biblioteca estándar (`string`, `random`, `argparse`).
- Antiplagio automático (este curso y anteriores): cambios propios, sin pegar código ajeno.

## Finales de línea (trampa real)
Git guarda los scripts en LF, pero `core.autocrlf=true` (gitconfig del sistema) los saca en **CRLF** en esta copia de Windows. Con CRLF fallan en Linux (`$'\r': command not found`, shebang roto). Nunca copies ni empaquetes los ficheros del working tree tal cual. Para llevarlos a la MV, clonar allí o pasarlos por `sed -i 's/\r$//'`.

## Validación (en Linux: MV o WSL; no hay build/test/lint)
```bash
P=$PWD; T=$(mktemp -d); tar -xzf ../docs/originales/1765832_pruebas.tar.gz -C "$T"; cd "$T/pruebas"
# 3.1: los tar traen subdirectorio (ebooks/, renombrados/)
mkdir a b; tar -xzf ej1/ebooks.tar.gz -C a; tar -xzf ej1/renombrados.tar.gz -C b
(cd a/ebooks && ls *.epub | "$P/ej1.sh" | bash) && diff <(ls a/ebooks) <(ls b/renombrados)
(cd ej2 && LC_ALL=es_ES.UTF-8 "$P/ej2.sh" disco1.txt disco2.txt malas.txt | diff - listado_resultado.txt)
(cd ej3 && "$P/ej3.py" fichero.txt | diff - resultado.txt)
(cd ej4 && "$P/ej4.py" -c 1000 -f contrasenas.txt | diff - contrasenas_chequeadas.txt)
"$P/ej4.py" -g 1000 -f "$T/gen.txt" && "$P/ej4.py" -c 1000 -f "$T/gen.txt" | grep -vc ' SI$'   # espera 0
```
- Un `diff` vacío es el criterio de aprobado.
- ej2 depende de la colación: el resultado esperado sale con un locale glibc `es_ES.UTF-8`/`en_US.UTF-8`. No sale con `C`/`C.UTF-8` (el WSL Ubuntu de este PC solo tiene `C.utf8`). Tampoco sale con el `sort` de Git Bash en Windows. Así que una diferencia de orden ahí no es un fallo del script.
- ej1, ej3 y ej4 también validan desde Git Bash con `python` (quitando `\r` de la salida con `tr -d '\r'`).

## Tarball de entrega
Plano, sin subdirectorios, `.tar.gz` (rar/zip/7z restan puntos). Desde este directorio, con LF y permisos 755 desde lo commiteado:
```bash
git -c core.autocrlf=false archive --format=tar.gz -o p3.tar.gz HEAD: ej1.sh ej2.sh ej3.py ej4.py
```
En la MV: `tar -czf p3.tar.gz ej1.sh ej2.sh ej3.py ej4.py`. El tarball y los vídeos van a `../entregas/` y **los sube el alumno**: el agente no entrega nada al Campus.

## Commits
Resúmenes cortos en español con prefijo de práctica: `P3: …`.
