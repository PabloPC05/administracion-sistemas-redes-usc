# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

P6 (gestión de usuarios) del repo ASR 2026/27 (público). Sigue también `../AGENTS.md` (fuentes de verdad, reglas duras, playbook). Límite T6 en Moodle: **25-nov 19:30**; la demo es en clase. Estado, runbook de la demo y validación: `notas.md`.

## Qué hay aquí
- `grupos.sh` (6.3) y `usuarios.py` (6.4): los dos scripts de entrega. Validados el 2026-11-23 en `cliente1` con la secuencia completa de la demo; 6.1 y 6.2 también configurados y probados allí.
- Reglas del alumno (generales en `../AGENTS.md`): (1) herramienta por orden **guion explícito > apuntes > otros recursos**; aquí, lo que no fija el guion sale de los apuntes (`../docs/originales/1765810_Apuntes_…pdf`): `useradd -p <hash>`, `passwd -x 30 -w 10`, `chmod 1770`, `subprocess.call` + código de salida, `stdout=open('/dev/null','w')`, clave aleatoria desde `/dev/urandom`, `edquota` (no `chpasswd`, `chage -M/-W`, setgid, `subprocess.run`, `DEVNULL`, `random`/`string`, `setquota`); lo que solo exige el guion (grupo exclusivo de argparse, `pwd`/`grp`, `passlib`, `print_help`) se queda. (2) **Implementación igual que el profesor** en todo lo que pueda serlo, salvo datos personales: mensajes de `grupos.sh`, 2 líneas en blanco al empezar `usuarios.py`, homes 755, claves de 8 a 11.
- Guion autoritativo: `../docs/extraidos/p6.txt` / `../docs/originales/1765848_practica6.pdf`. El texto extraído pierde `_` y espacios: `arbol grupos.txt` es `arbol_grupos.txt` y `ejecucion usuarios.txt` es `ejecucion_usuarios1.txt`.
- Datos del Campus (no se modifican nunca): `../docs/originales/1765849_files.tar.gz` → `files/` con `crea_usuarios1.sh`, `crea_usuarios2.sh`, `recupera.sh`, `ejecucion_usuarios{1,2}.txt`, `arbol_{grupos,usuarios}.txt`. `arbol_usuarios.txt` viene truncado (le falta la sección `./sistemas/work:`).
- Vídeos: `../docs/originales/17658{50,51,52}_entrega6.*.mp4`. Transcripciones y capturas sin versionar en `../docs/transcripciones/` (`frames/<vídeo>/tNNNN.png`, NNNN = segundo). En este Mac el comando de `../AGENTS.md` falla (Python 3.15, PyAV ≥ 14); funciona así, desde la raíz:
  `uv run --python 3.12 --with faster-whisper --with "av<14" --no-project python scripts/transcribir_videos.py --filter entrega6 --model small --language es`
- Errata del `README.md`: lista `-f` en `usuarios.py`; el guion de 6.4 no lo tiene.

## La MV `cliente1`
- UTM (x86 emulada), IP `192.168.64.4`, puerto 22 (las redirecciones 2222 de VirtualBox del vídeo no aplican). Dominio `pablo.pardo.cotos`.
- Scripts y ficheros del Campus directamente en `/home/pablo` (como el profesor en su home). Usuarios de prueba `otpw` (6.1) y `quota` (6.2) incluidos en las `.ori`.
- Las contraseñas las da el alumno en el chat cuando hace falta; nunca van al repo (tampoco el prefijo OTPW).
- Para trabajar como root sin teclear contraseñas: clave SSH temporal en `/root/.ssh/authorized_keys` (comentario `claude-temporal-p6`) y quitarla al terminar.

## Lo que el código debe respetar
- `crea_usuarios*.sh` llaman a `./usuarios.py`: mismo directorio, permiso de ejecución y finales LF.
- Salida de error = `ejecucion_usuarios2.txt`: la línea `usage: usuarios.py [-h] [-u U] [-d D] [-p P] [-j | -e]` depende del **orden** de `add_argument` (`-u`, `-d`, `-p`, luego el grupo `-j|-e`) y de los `metavar`; mensajes literales `Error. El usuario X existe`, `Error al crear el usuario X` (dpto inexistente) y `Error. No se ha indicado usuario y/o departamento` + `print_help()` con descripción `Crea usuarios`.
- Salida de éxito = formato de `ejecucion_usuarios1.txt`. `passwd -x/-w` imprime "información de caducidad cambiada": se manda a `DEVNULL` para no romperlo.
- `recupera.sh` restaura `/etc/{passwd,shadow,group,gshadow}` desde las `.ori`: cualquier usuario creado después de las `.ori` desaparece en la demo.

## Validación (no hay build/test/lint)
- La prueba real es en `cliente1` como root. En macOS no hay `useradd`, `passwd -x` ni Docker; solo se pueden probar los errores de argparse (con `passlib` o un stub).
- Comparaciones esperadas: `diff <(tail -n +2 ejecucion_usuarios2.txt) <salida de crea_usuarios2>` vacío (con `PYTHONUNBUFFERED=1` si se redirige a fichero, para que las líneas en blanco no se reordenen tras stderr); `lista.txt` igual a `ejecucion_usuarios1.txt` tapando `clave:` salvo 2 líneas en blanco iniciales; `ls -Rl /home` igual a `arbol_usuarios.txt` en permisos, dueños, grupos y nombres.
- Probar permisos con `su - <usuario> -c '…'` como root: matriz de departamentos, `work` (crear y borrar del dpto), `comun` (sticky) y `comunJefes` (solo jefes).

## 6.1 OTPW y 6.2 cuotas: trampas
- Como en los apuntes, las líneas de `pam_otpw.so` están en `/etc/pam.d/common-auth`, antes de `pam_unix`. Afectan también a `su`; para root y usuarios sin `~/.otpw` pasa a la contraseña normal.
- OpenSSH 10: `ChallengeResponseAuthentication` es alias de `KbdInteractiveAuthentication` y sshd se queda con el **primer** valor: cambiar la línea `no` que trae Debian, no añadir otra. Comprobar con `sshd -T`.
- OTPW: 2 min para responder (LoginGraceTime); un login cortado deja `~/.otpw.lock` y pide 3 claves (borrarlo). Con `sufficient` la contraseña normal también entra, así que la demo debe usar la clave de la lista.
- Cuotas: el núcleo 6.12 ya no imprime "warning, user file quota exceeded"; `quota` muestra `*` y `7days`. Se activan solas al arrancar (`quotaon@home.service`).

## Finales de línea y tarball
- `grupos.sh`, `usuarios.py`, `notas.md` y `CLAUDE.md` están en LF; `README.md` sigue en CRLF (ruido de Windows; `core.autocrlf` no está puesto en este Mac). Con CRLF los scripts fallan en Linux: pasa siempre por `tr -d '\r'` lo que vaya a la MV o al tarball.
- Los cambios del 2026-11-23 no están commiteados: el tarball se hace desde el working tree, no desde `HEAD`:
```bash
T=$(mktemp -d); for f in grupos.sh usuarios.py; do tr -d '\r' < "$f" > "$T/$f"; done
chmod 755 "$T"/*; COPYFILE_DISABLE=1 tar --no-xattrs -czf ../entregas/p6.tar.gz -C "$T" grupos.sh usuarios.py
```
- `../entregas/` lo sube el alumno al Campus.

## Commits
Resúmenes cortos en español con prefijo: `P6: …`.
