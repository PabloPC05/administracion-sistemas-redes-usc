# P4 — notas (4.1–4.3 en cualquier Linux; 4.4–4.5 en cliente)

Guion: `docs/originales/1765838_practica4.pdf` / `docs/extraidos/p4.txt`.
Binarios: `docs/originales/1765839_programas.tgz` (`test1/2/3`, x86_64).
Límite T4: 30-oct 14:00. Entrega: txt con 4.1–4.3 por USC virtual + demo 4.4/4.5.

## 4.1 CPU (txt)
`apt-get install psmisc strace at dump bsdmainutils` (killall está en psmisc);
núcleos: `/proc/cpuinfo` o `nproc`/`lscpu`. `chmod +x test*`, `./test1 &` +
`top`, pulsar `f` y activar núcleo (P) e hilos: contar procesos/hilos y núcleo.
CPU vs memoria según %CPU/%MEM/TIME+. `kill -STOP <pid>` (pausa: estado T en
top), `kill -CONT` (reanuda), `killall test1`. `ulimit -a`, `ulimit -t 5` y
`./test1` en fg en ese shell → muere por CPU (solo afecta a ese shell).

## 4.2 análisis (txt)
`./test1` en fg → `Ctrl-Z`, `bg`, `fg`, `Ctrl-C`, comprobar con top.
`./test1 &` + `./test2 &`: comparar top (test2 = memoria: %MEM alto, muchas
llamadas de reserva). `strace -c ./test2` ~1 min → `Ctrl-C`: syscall con más
llamadas (`man` para decir qué es) y si cuadra con top. `strace ./test2` (sin
-c): bytes por llamada de reserva una vez estable + `getconf PAGESIZE` →
páginas por llamada.

## 4.3 funciones (txt)
`strace -c ./test3` ~20 s → syscall dominante. `./test3` en fg + en otro
terminal `ls -l /proc/<PID>/fd` (a qué ficheros/pseudoficheros apunta).
`Ctrl-C` no lo mata (`signal(SIGINT,SIG_IGN)` en el fuente) pero
`kill -KILL <pid>` sí: explicar señales.

## 4.4 at/cron en cliente (demo `entrega4.4`)
Como usuario: `echo 'echo "Hola Mundo"' | at now + 1 minute`, `atq` (pendientes);
la salida llega por **correo local** (`mail`). Como root: script ejecutable en
`/usr/local/bin` con las 2 líneas (`>> /var/log/trabajan.log`, con `w`) +
cron `*/2 * * * * /usr/local/bin/<script>` (con salto de línea final),
`crontab -l`, esperar, `cat /var/log/trabajan.log`.
Demo: `dnsdomainname` + correo del `at` + contenido del log.

## 4.5 dump en cliente (demo `entrega4.5`)
`apt-get install dump`. En home de usuario (no root): crear dir;
`dump -0 -f /root/cinta0.dump /home`; crear fichero nuevo en el dir;
`dump -5 -f /root/cinta5.dump /home`; borrar el dir; en `/root`:
`restore -r -f /root/cinta0.dump` y luego la de nivel 5 (restaura en `./`).
Demo: `dnsdomainname` + `ls` del dir de usuario con lo restaurado.

## Mediciones tomadas aquí (2026-09-09, Linux x86_64 6 núcleos, ¡repetir en tu máquina!)
- `nproc` = 6, `getconf PAGESIZE` = 4096 (en tu PC/MV saldrá lo suyo).
- **test1**: UNA ejecución crea **2 procesos × 3 hilos** (NLWP=3); cada proceso
  ~160-190% CPU y %MEM 0.0, RSS <1 MB → **CPU-intensivo** (campos top: %CPU
  alto, %MEM 0.0, TIME+ creciendo). Núcleo (PSR) variable: el planificador los
  migra (vistos en 0,1,2,4,5).
- `kill -STOP <pid>`: ese proceso pasa a estado **T**, %CPU 0.0; el gemelo sigue
  ~190%. `kill -CONT` lo reanuda (vuelve a S + %CPU alto).
- `(ulimit -t 5; ./test1)`: muere por límite de CPU (bash: "Killed", exit 137 =
  SIGXCPU y luego SIGKILL). Solo afecta a ese shell.
- **test2 vs test1**: 1 proceso × 1 hilo, ~90% CPU pero VSZ 1,5 GB y RSS ~1 GB
  creciendo (%MEM 8,6% y subiendo) → **memoria-intensivo** (reserva malloc).
- **test3**: fds → `0 -> /dev/null`, `1,2 -> socket:[…]` (hilos/funciones
  comunicándose por sockets). `kill -INT` NO lo mata (ignora SIGINT en fuente);
  `kill -KILL` sí.
- FALTA (sin strace/at aquí): syscall dominante de test2/test3 con `strace -c`,
  bytes por llamada de reserva, y 4.4/4.5 en cliente.

## Estado
- [x] Runbook + demos + mediciones base (este fichero)
- [ ] txt 4.1–4.3 (completar strace + medir en tu máquina) + 4.4/4.5 en cliente + snapshot
