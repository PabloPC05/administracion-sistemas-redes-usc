# P6 — notas (todo hecho y validado en cliente1)

Guion: `docs/originales/1765848_practica6.pdf` / `docs/extraidos/p6.txt`.
Datos: `docs/originales/1765849_files.tar.gz`. Todo en **cliente**.
Límite T6: 25-nov 19:30. Entrega: `tar.gz` plano con ambos scripts + demo.
Teoría: `docs/originales/1765810_Apuntes_…pdf`, apartados 3.4 (usuarios, OTPW, cuotas) y permisos especiales (pp. 159-161).

## Estado (2026-11-23)
- [x] 6.1 OTPW en cliente1 (usuario `otpw`)
- [x] 6.2 cuotas en cliente1 (usuario `quota`)
- [x] 6.3/6.4 scripts probados en cliente1 con la secuencia completa de la demo
- [x] `entregas/p6.tar.gz` (grupos.sh + usuarios.py, plano, LF, 755)
- [ ] subirlo al Campus (lo hace el alumno) antes del 25-nov 19:30
- [ ] demo en clase

## Cambios del 2026-11-23: solo apuntes y salidas iguales a las del profesor
Criterio del alumno: comandos y funciones que enseñan los apuntes, y la implementación igual que el profesor
en todo lo que pueda serlo (solo cambian los datos personales).
- `grupos.sh`: `comunJefes` con `chmod 1770` (sticky, como `arbol_grupos.txt`; antes 3770); `mkdir` sin `-p`;
  imprime `CREAMOS GRUPOS Y DIRECTORIOS` y `CREAMOS EL DIRECTORIO COMUN`, como en el vídeo.
- `usuarios.py`:
  - clave cifrada en `useradd -p <hash>` (apuntes 3.4.3), no `chpasswd -e`;
  - caducidad con `passwd -x 30 -w 10` (apuntes), no `chage -M -W`; su mensaje a `/dev/null`;
  - órdenes con `subprocess.call` y comprobación del código, como el ejemplo de los apuntes (no `subprocess.run`);
  - clave aleatoria de 8 a 11 caracteres sacada de `/dev/urandom` (apuntes), sin `random`/`string`;
  - dos líneas en blanco al empezar (también antes de los errores de argparse), como el script del profesor;
  - `chmod 755` al home, como en `arbol_usuarios.txt`.
- Se mantiene lo que no está en los apuntes pero exige el guion: grupo exclusivo de argparse,
  `pwd`/`grp` con try/except KeyError, `passlib.hash.md5_crypt` y `print_help()` (la ayuda de `ejecucion_usuarios2.txt`).

## Validación en cliente1 (2026-11-23, Debian 13, kernel 6.12)
- `crea_usuarios2.sh` idéntico byte a byte a `ejecucion_usuarios2.txt` (quitando la línea del prompt).
- `lista.txt` idéntico a `ejecucion_usuarios1.txt` salvo las claves aleatorias y las 2 líneas en blanco del
  principio, que el fichero del profesor no tiene (su script también las imprime: se ven en su `crea_usuarios2`).
- `ls -Rl /home` idéntico a `arbol_usuarios.txt` en permisos, dueños, grupos y nombres (ese fichero viene
  truncado: le falta la sección `./sistemas/work:`).
- 13 usuarios: grupo primario y secundario, GECOS `usuario,dpto`, home 755, `/bin/bash`, caducidad 30/10, hash `$1$`, enlaces.
- 81 pruebas de permisos con los propios usuarios, 0 fallos: cada uno solo entra en su dpto; en `work` crea y
  borra todo el dpto; en `comun` todos crean y solo el dueño borra; `comunJefes` solo jefes, sin borrar lo de otros.
- Login por SSH de puri (clave aleatoria) y pepito (clave fija), y de `otpw` con OTPW: OK.
- Lo que no puede ser igual: claves aleatorias, fechas/tamaños/UIDs, y el aviso de cuota débil (núcleo, ver 6.2).

## 6.1 OTPW (apuntes pp. 200-201; demo `entrega6.1`)
- `apt-get install otpw-bin libpam-otpw`; usuario `otpw` con `adduser`.
- `/etc/pam.d/common-auth`, antes de la línea de `pam_unix`: `auth sufficient pam_otpw.so` y
  `session optional pam_otpw.so`. Copias originales: `common-auth.antes-otpw` y `sshd.antes-otpw`.
- `/etc/ssh/sshd_config`: cambiar la línea existente `KbdInteractiveAuthentication no` a `yes` (sshd usa el
  primer valor: no añadir otra al final), `UsePAM yes`, `systemctl reload ssh` (pasos de los apuntes).
- Como `otpw`: `otpw-gen > claves.txt` (el prefijo no se apunta aquí).
- Demo: `ssh otpw@192.168.64.4` (UTM; el vídeo usa `-p 2222 localhost` de VirtualBox) → `Password NNN:` →
  prefijo + clave NNN sin espacios → `dnsdomainname`. Hay 2 min (LoginGraceTime): tener `claves.txt` abierto antes.
- Si un login se corta queda `~/.otpw.lock` y pide 3 claves a la vez: borrar el lock como root.
- Con `sufficient`, la contraseña normal también entra si OTPW falla: en la demo, usar la clave de la lista.

## 6.2 cuotas (apuntes pp. 202-203; demo `entrega6.2`)
- `apt-get install quota`; usuario `quota` con `adduser`.
- fstab de /home: `defaults,usrquota,grpquota`; `mount -vo remount /home`; `quotacheck -vguma`; `quotaon -va`
  (pasos de los apuntes). Los avisos "external quota files … deprecated" y el de systemd sobre fstab son normales.
- Límites con `edquota -u quota`: bloques 100 soft / 125 hard (kB), inodos 10 / 15 (puestos así el 2026-11-23).
- Se activan solas al arrancar (`quotaon@home.service`).
- Demo: `ssh quota@192.168.64.4`, `dnsdomainname`, `quota` (4 ficheros de partida), `touch` de 7 → `11*` y
  `7days`; `touch` de 5 más → el 16.º da "Se ha excedido la cuota de disco". Debian 13 no imprime
  "warning, user file quota exceeded" (sí sale en el vídeo). Borrar luego los ficheros de prueba.

## 6.3/6.4 demo (`entrega6.4`, guion §6.4.11)
- En cliente1, scripts y ficheros del Campus directamente en `/home/pablo` (como el profesor, en su home). Las `.ori` se hicieron DESPUÉS de crear
  `otpw` y `quota`; si no, `recupera.sh` los borra (le pasó al profesor en su vídeo).
- Como root: `./recupera.sh`, `./grupos.sh`, `./crea_usuarios1.sh &> lista.txt`, `./crea_usuarios2.sh`
  → `dnsdomainname` → `ls -Rl /home | less` → `less lista.txt`.
- Login: `su puri -` como root (no pide clave) y otra vez `su puri -` ya como puri (pide la de `lista.txt`);
  `touch` en `~`, `/home/comun` y `/home/sistemas/work` funciona; `cd /home/comun/comunJefes` y
  `cd /home/rrhh` dan "Permiso denegado". Escribir los comandos de uno en uno.
