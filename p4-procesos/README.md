# P4 — Gestión de procesos (T4, límite 30-oct 14:00, 10 ptos)

Guion: `docs/originales/1765838_practica4.pdf`. Binarios: `programas.tgz` (+ARM).

- **4.1 CPU (2.5p):** `psutils(strace,at,dump,bsdmainutils)`, `nproc`, `test1` en bg + `top` (núcleo, hilos, %CPU/%MEM), `kill -STOP/CONT`, `killall`, `ulimit -t 5` + fg. Entrega en txt.
- **4.2 análisis (2.5p):** jobs (`^Z/bg/fg/^C`), `test1` vs `test2` en top, `strace -c` 1 min (syscall dominante), `strace` memoria (`getconf PAGESIZE`, bytes/páginas por llamada). Entrega en txt.
- **4.3 funciones (2.5p):** `strace -c ./test3`, fds en `/proc/PID/fd`, `^C` vs `kill -KILL` (`signal(SIGINT,SIG_IGN)`). Entrega en txt.
- **4.4 at/cron (1.5p, en cliente):** `at` como usuario ("Hola Mundo" en 1 min), script `/usr/local/bin` + cron cada 2 min → `/var/log/trabajan.log`. Entrega: `dnsdomainname` + ejecución `at` + contenido del log.
- **4.5 dump (1p, en cliente):** `dump` nivel 0 de /home a `/root/cinta0.dump`, nivel 5 tras crear fichero, borrar, restaurar 0+5. Entrega: `dnsdomainname` + elementos restaurados.
