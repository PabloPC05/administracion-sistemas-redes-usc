# P6 — Gestión de usuarios (T6, límite 25-nov 19:30, 10 ptos)

Guion: `docs/originales/1765848_practica6.pdf`. Todo en **cliente**. Backup previo de `/etc/{passwd,shadow,group,gshadow}` (.ori).

- **6.1 OTPW (1p):** usuario + claves de un solo uso para SSH. Entrega: login con OTP.
- **6.2 quotas (1p):** 100 kB soft/125 kB hard + 10/15 ficheros en /home, probar límites (`dd`). Entrega: listado + demos de soft/hard.
- **6.3 `grupos.sh` bash (4p):** 7 dptos (gerencia…contabilidad) + jefes/empleados en lazo, `/home/{dpto}` solo su dpto (ver `arbol_grupos.txt`), `work` por dpto (crear+borrar del dpto, nada otros), `/home/comun` (sticky: crear todos, borrar solo dueño/root) + `comunJefes` solo jefes.
- **6.4 `usuarios.py` (4p):** `argparse -u -d -j/-e(exclusivo) -p -f`, `pwd/grp`+try/except, `subprocess useradd` (`-m -d`, grupos, GECOS `usuario,departamento`, shell bash), `passlib md5_crypt`, caducidad 30/10 días, symlinks a work+comun(+comunJefes), imprime login+clave. Probar con `crea_usuarios1.sh` vs `ejecucion_usuarios.txt` + `arbol_usuarios.txt` (`recupera.sh` para limpiar).

Entrega: `tar.gz` plano con ambos scripts + demo (`recupera,grupos,crea1 &>lista.txt,crea2`, `dnsdomainname`, `ls -Rl /home`, `less lista.txt`, login y permisos cruzados).
