# Administración de Sistemas e Redes (USC) — Prácticas

Prácticas de la asignatura **Administración de Sistemas e Redes** (ASR, G4012322) del **Grado en Ingeniería Informática de la Universidade de Santiago de Compostela (USC)**, curso 2026/2027. Autor: Pablo Pardo ([@PabloPC05](https://github.com/PabloPC05)).

Están las ocho prácticas, cada una en su carpeta, con mis notas de trabajo, los scripts, las chuletas para enseñarlas en clase y lo entregado. También está todo el material del Campus Virtual (guiones, vídeos del profesor, ficheros de prueba, apuntes y preguntas de examen), las transcripciones de los vídeos y **las máquinas virtuales**, que por su tamaño van en la [Release `maquinas-virtuales`](https://github.com/PabloPC05/administracion-sistemas-redes-usc/releases/tag/maquinas-virtuales).

> **Aviso.** Las prácticas son individuales y la asignatura pasa un detector automático de plagio que compara con los cursos anteriores ([`docs/originales/1765809_ejemplos_plagios_detectados.pdf`](docs/originales/1765809_ejemplos_plagios_detectados.pdf)). Además, cada alumno pone sus propios datos en todo (dominio, usuario, grupo LVM). Úsalo para entender cómo se hace, no para copiarlo.

## Índice

- [Cómo está organizado](#cómo-está-organizado)
- [Entorno y datos propios](#entorno-y-datos-propios)
- [P1 — Instalación del sistema](#p1--instalación-del-sistema)
- [P2 — Instalación de software](#p2--instalación-de-software)
- [P3 — Programación de scripts](#p3--programación-de-scripts)
- [P4 — Gestión de procesos](#p4--gestión-de-procesos)
- [P5 — Gestión de ficheros](#p5--gestión-de-ficheros)
- [P6 — Gestión de usuarios](#p6--gestión-de-usuarios)
- [P7 — Gestión de redes](#p7--gestión-de-redes)
- [P8 — Gestión de servicios](#p8--gestión-de-servicios)
- [Máquinas virtuales](#máquinas-virtuales)
- [Material del Campus: `docs/`](#material-del-campus-docs)
- [Scripts de apoyo: `scripts/`](#scripts-de-apoyo-scripts)
- [Lo que no está](#lo-que-no-está)

## Cómo está organizado

| Ruta | Qué es |
|------|--------|
| `p1-instalacion-sistema/` … `p8-servicios/` | Una carpeta por práctica: `README.md` (resumen del guion y de lo que hay que enseñar), `notas.md` (bitácora de lo que hice, con comandos y comprobaciones) y los ficheros propios de cada una. |
| `entregas/` | Lo preparado para subir al Campus Virtual: la P3 (scripts y vídeos) y la P6 (scripts). |
| `docs/originales/` | Los 43 recursos del Campus tal como se descargaron, con `manifest.json` (tamaño, SHA-256 y URL de origen de cada uno). |
| `docs/extraidos/` | El texto de los ocho guiones (`p1.txt` … `p8.txt`), sacado de los PDF para poder buscar en él. |
| `docs/transcripciones/` | Transcripciones automáticas de vídeos del profesor y de dos clases, y fotogramas de los vídeos de la P6. |
| `docs/*.md` | Planificación inicial: objetivo, prerrequisitos, inventario del Campus y cómo se transcribe. |
| `scripts/` | Descarga del material del Campus y transcripción de vídeos. |
| `Apuntes_de_Administracion_De_Sistemas_Y_Redes.pdf` | Los apuntes de la asignatura (copia del de `docs/originales/`). |
| `AGENTS.md` y los `CLAUDE.md`/`AGENTS.md` de las carpetas | Instrucciones para los asistentes de código con los que trabajé: fuentes de verdad, reglas y trampas de cada práctica. |
| [Release `maquinas-virtuales`](https://github.com/PabloPC05/administracion-sistemas-redes-usc/releases/tag/maquinas-virtuales) | Las 11 máquinas virtuales de la asignatura. |

Los textos de las notas se escribieron mientras hacía cada práctica, a veces dictando a un asistente: hablan en presente («pendiente», «el alumno confirma») y algunas casillas de «Estado» se quedaron sin marcar aunque la práctica se terminó. Este README es el resumen al final del curso.

## Entorno y datos propios

- Todas las máquinas son **Debian 13 (trixie) amd64**, instaladas desde la `netinst` como pide el guion.
- La P1 y la P2 se hicieron en **VirtualBox** sobre un PC con Windows. El 26 de octubre de 2026 las máquinas pasaron a **UTM** (QEMU emulando x86_64) en un Mac con Apple Silicon, convirtiendo los discos a qcow2; de ahí en adelante todo es en UTM. Las preguntas 4.1–4.3 de la P4 se respondieron en una MV Ubuntu 24.04 ARM con los binarios ARM del profesor.
- El guion obliga a poner datos propios en todo, para comprobar la autoría:
  - dominio `pablo.pardo.cotos`;
  - usuario `pablo` (nombre completo «Pablo Pardo Cotos»);
  - grupo de volúmenes LVM del servidor `pablo_pardo_cotos` (el guion lo escribe con espacios, pero LVM no los admite);
  - base LDAP `dc=pablo,dc=pardo,dc=cotos`.

| Práctica | Tarea del Campus | Fecha límite (2026) | Cómo se entregaba |
|----------|------------------|---------------------|-------------------|
| P1 Instalación del sistema | T1 | 25 de septiembre, 14:00 | Demo en clase |
| P2 Instalación de software | T2 | 2 de octubre, 14:00 | Demo en clase + fichero con los comandos `dpkg` |
| P3 Programación de scripts | T3 | 25 de octubre, 23:59 | Scripts en `.tar.gz` y cuatro vídeos por el Campus |
| P4 Gestión de procesos | T4 | 30 de octubre, 14:00 | Fichero de texto con 4.1–4.3 + demo de 4.4 y 4.5 |
| P5 Gestión de ficheros | T5 | 11 de noviembre, 19:30 | Fichero con los `find` + demo LVM en clase |
| P6 Gestión de usuarios | T6 | 25 de noviembre, 19:30 | Scripts en `.tar.gz` por el Campus + demo en clase |
| P7 Gestión de redes | T7 | Último día de clase de cada grupo (1–3 de diciembre) | Demo en clase |
| P8 Gestión de servicios | T8 | Último día de clase de cada grupo (1–4 de diciembre) | Demo en clase |

## P1 — Instalación del sistema

Instalar dos máquinas: un **cliente** sencillo y un **servidor** con LVM y cifrado, y proteger el arranque del cliente con contraseña de GRUB.

**Material del enunciado:** `docs/originales/1765813_practica1.pdf` (texto en `docs/extraidos/p1.txt`) y los vídeos `1765814_p1.1_instalar_cliente_efi.mp4`, `1765815_p1.2_instalar_servidor_efi.mp4`, `1765816_p1.9_backups.mp4` y los ejemplos de entrega `1765817_entrega1.1_cliente_efi.mp4`, `1765818_entrega1.2_servidor_efi.mp4` y `1765819_entrega1.3_grub_efi.mp4`.

**Lo que hice:**
- `cliente1`: 2 GB de RAM, EFI, disco de 50 GB, particionado guiado con `/home` aparte y sin escritorio.
- `servidor`: 2 GB de RAM, EFI, discos de 100 y 50 GB; `/boot` y EFI fuera de LVM y el resto en el grupo `pablo_pardo_cotos` con seis volúmenes: `homevol` (btrfs, `/home`), `rootvol` (ext4, `/`), `usrvol` (ext4, `/usr`), `varvol` (XFS, `/var`), `tmpvol` (ext3, `/tmp`) y `swapvol`. `home`, `root` y `var` van cifrados con LUKS y tres contraseñas distintas; la swap, con clave aleatoria en cada arranque.
- GRUB de `cliente1`: superusuario `pablo` con hash `grub-mkpasswd-pbkdf2` en `/etc/grub.d/40_custom` y `--unrestricted` solo en la entrada normal de `10_linux`, así que Debian arranca sin clave y las opciones avanzadas, la edición (`e`) y la consola (`c`) la piden.
- Hubo dos intentos: el primero (16 de septiembre) dejó el servidor con las tres claves LUKS iguales, que el guion no admite, y se reinstaló todo desde cero el 17.

**Ficheros:**
- `notas.md`: los pasos de instalación, la checklist de la demo copiada de los vídeos, los problemas conocidos y la bitácora de las comprobaciones hasta la exportación final.
- `demostracion-p1.html`: qué enseñar al profesor en cada apartado y qué debe salir.
- `capturas/`: 24 capturas del primer intento (particionado, LVM, cifrado, montajes y un problema de DNS durante la instalación), `bitacora.html` (la explicación de ese intento con las capturas), `repaso-p1.html` (comandos, conceptos y posibles preguntas) y `README.md` (resumen del guion).
- Las máquinas: `cliente1-base.ova` y `servidor-base.ova` (primer intento) y `cliente1-practica1-final.ova` y `servidor-practica1-final.ova` (las de la entrega), en la Release.

## P2 — Instalación de software

Gestionar paquetes a mano con `dpkg`, con APT, desde las fuentes y desde otros formatos.

**Material del enunciado:** `docs/originales/1765823_practica2.pdf` (también copiado en `p2-instalacion-software/practica2.pdf`), el vídeo `1765824_p2.0_conexion_PC_MV.mp4`, los ejemplos `1765825_entrega2.2_servidor.mp4` y `1765826_entrega2.5_cliente.mp4`, y los RPM de Fedora `1765827_xsnow-3.8.5-1.fc43.x86_64.rpm` y `1765828_xsnow-3.8.5-2.fc43.aarch64.rpm`.

**Lo que hice:**
- Acceso por SSH desde el PC con redirección de puertos de VirtualBox: `cliente1` en el 2222 y `servidor` en el 3333.
- 2.1 y 2.2, en el servidor: búsquedas con `dpkg -l`, `dpkg -S`, `dpkg-reconfigure tzdata`, instalar `why3` a mano y ver por qué fallan sus dependencias, y después APT (`openssh-server`, `vim`, `net-tools`, `nedit`) y paso de un fichero del PC al servidor con `sftp`.
- 2.3 a 2.5, en `cliente1-p2`, un clon de `cliente1` para no cargar el cliente: `contrib` y `non-free`, Firefox ESR, X11 con xfce4 y xdm, `ncftp` compilado desde las fuentes de Debian, `xsnow` convertido de RPM a `.deb` con `alien`, `gnuchess` 6.2.9 compilado a mano (`/usr/local/bin/gnuchess`) y el repositorio deb-multimedia para instalar `deadbeef`.

**Ficheros:**
- `comandos-dpkg.txt`: el fichero de comandos de 2.1 que pedía la entrega.
- `notas.md`: los pasos por apartado y la bitácora del 28 y 29 de septiembre, con las incidencias (la red de la MV, que falló mientras había VPN activas en el PC, una errata `hhttps` en `sources.list`, o un `apt-get upgrade` que cambió el `xsnow` convertido por el de Debian).
- `guia-entrega.html`: la chuleta de la demo.
- `README.md` y `AGENTS.md`: resumen del guion e instrucciones para asistentes.
- Las máquinas: `cliente1-p2`, y `servidor-antiguo` para el servidor, en la Release.

## P3 — Programación de scripts

Cuatro scripts: dos en Bash con `sed`/`awk` y dos en Python con `argparse`.

**Material del enunciado:** `docs/originales/1765831_practica3.pdf` (copiado en `p3-scripts/practica3.pdf`), los datos de prueba `1765832_pruebas.tar.gz` y los vídeos de ejemplo `1765833` a `1765836` (`entrega3.1` a `entrega3.4`).

**Lo que hice** (en `p3-scripts/`):
- `ej1.sh`: lee nombres `tituloXautor.epub` y escribe con `sed` las órdenes `mv` para dejarlos como `autor-titulo-X.epub`; se usa como `ls *.epub | ./ej1.sh | bash`.
- `ej2.sh`: junta `disco1.txt` y `disco2.txt`, quita las películas de `malas.txt` y saca `TITULO TAMANO DISCO` en mayúsculas y ordenado.
- `ej3.py`: comprueba si los paréntesis de cada línea de un fichero están equilibrados y escribe `línea SI|NO`.
- `ej4.py`: con `-c num` comprueba contraseñas según las reglas del guion, con `-g num` las genera (de 8 a 12 caracteres) y con `-f fichero` lee o escribe en un fichero; `-c` y `-g` son incompatibles.
- Los cuatro dan exactamente la salida de referencia del profesor (`diff` vacío con `renombrados.tar.gz`, `listado_resultado.txt`, `resultado.txt` y `contrasenas_chequeadas.txt`). El guion y los vídeos llaman `ej5` a la carpeta de contraseñas: es `ej4`.

**Ficheros:**
- `p3.tar.gz`: los cuatro scripts en un `.tar.gz` plano, como pide el guion.
- `guia-entrega.md`: cómo crear el tarball, preparar la MV y grabar los cuatro vídeos.
- `notas.md`, `README.md` y `CLAUDE.md`: validación, resumen del guion e instrucciones para asistentes.
- `../entregas/p3/`: lo preparado para la entrega del Campus el 25 de octubre de 2026: `p3.tar.gz` y los vídeos `entrega3.1.mp4` a `entrega3.4.mp4` (grabaciones de terminal sin sonido). `../entregas/p3_todo.zip` junta los cinco ficheros.

## P4 — Gestión de procesos

Observar procesos con `top`, `kill`, `ulimit` y `strace`, y programar tareas con `at`, `cron` y `dump`.

**Material del enunciado:** `docs/originales/1765838_practica4.pdf`, los binarios `1765839_programas.tgz` (x86_64) y `1765840_programas_version_para_ARM.tgz`, y los ejemplos `1765841_entrega4.4_auto.mp4` y `1765842_entrega4.5_backup.mp4`.

**Lo que hice:**
- 4.1–4.3: análisis de los programas del profesor. `test1` gasta CPU (dos procesos de tres hilos), `test2` gasta memoria (reserva continua con `mmap`) y `test3` ignora `SIGINT`, así que `Ctrl-C` no lo mata y `kill -KILL` sí.
- 4.4 en `cliente1`: un `at` con «Hola Mundo» que llega por el correo local y un script en `/usr/local/bin` que `cron` ejecuta cada dos minutos y escribe en `/var/log/trabajan.log`.
- 4.5 en `cliente1`: copia de `/home` con `dump` de nivel 0 y de nivel 5, borrado y recuperación con `restore`.

**Ficheros:**
- `respuestas_p4_PabloPardo.txt`: el texto entregado con las respuestas de 4.1, 4.2 y 4.3 y las salidas de los comandos.
- `demo_4.4-4.5.txt`: la chuleta para enseñar 4.4 y 4.5 en clase.
- `notas.md`, `README.md` y `CLAUDE.md`.

## P5 — Gestión de ficheros

Búsquedas con `find` y ampliación del almacenamiento cifrado del servidor.

**Material del enunciado:** `docs/originales/1765844_practica5.pdf`, `1765845_pruebas.tgz` y el ejemplo `1765846_entrega5.5_lvm.mp4`.

**Lo que hice:**
- 5.1: las cinco búsquedas con `find` (permisos exactos y mínimos, nombre sin distinguir mayúsculas y tamaño, excluir una ruta con `-prune` y copiar lo modificado hace más de un año con `-exec`).
- 5.2–5.5, en el servidor: un tercer disco de 75 GB añadido al grupo LVM, una segunda swap cifrada con clave aleatoria, `/tmp` ampliado y pasado a LUKS, `/var` y `/home` ampliados en caliente (`fsadm` en XFS, `btrfs filesystem resize max`), y ficheros de clave en `/etc/keys` para que el arranque pida solo la clave de `/`.

**Ficheros:**
- `respuestas_p5_PabloPardo.txt`: el fichero entregado con los cinco `find`.
- `notas.md` (los pasos de 5.2–5.5 con los comandos), `README.md` y `CLAUDE.md`.
- La máquina: `servidor-antiguo` en la Release (con los tres discos). `servidor-2` es la copia del servidor sin el tercer disco.

## P6 — Gestión de usuarios

Contraseñas de un solo uso, cuotas de disco y dos scripts que crean grupos, directorios y usuarios de una empresa.

**Material del enunciado:** `docs/originales/1765848_practica6.pdf`, `1765849_files.tar.gz` (scripts de prueba y salidas de referencia) y los ejemplos `1765850_entrega6.1_otpw.mp4`, `1765851_entrega6.2_quota.mp4` y `1765852_entrega6.4_users.mp4`.

**Lo que hice** (todo en `cliente1`):
- 6.1 OTPW: `pam_otpw` en `common-auth` y SSH con `KbdInteractiveAuthentication yes`; el usuario `otpw` entra con claves de un solo uso.
- 6.2 cuotas: `usrquota,grpquota` en `/home` y el usuario `quota` limitado a 100/125 kB y 10/15 ficheros.
- 6.3 `grupos.sh`: siete departamentos con jefes y empleados, `/home/<dpto>` solo para su departamento, `work` para crear y borrar dentro del departamento, `/home/comun` con *sticky bit* y `comunJefes` solo para jefes.
- 6.4 `usuarios.py`: crea usuarios con `useradd` y opciones de `argparse` (`-u -d -j/-e -p -f`), clave cifrada con `passlib` (`md5_crypt`) o aleatoria, caducidad de 30 días con aviso a los 10 y enlaces a las carpetas comunes. Sigue lo que enseñan los apuntes y reproduce la salida del profesor: `crea_usuarios2.sh` da exactamente `ejecucion_usuarios2.txt`, y 81 pruebas de permisos con los propios usuarios pasaron sin fallos.

**Ficheros:**
- `grupos.sh` y `usuarios.py`.
- `notas.md` (validación y pasos de cada apartado), `README.md` y `CLAUDE.md`.
- `../entregas/p6.tar.gz`: el `.tar.gz` plano para el Campus, con los dos scripts.

## P7 — Gestión de redes

Montar una red con cuatro máquinas: una pasarela con NAT, un servidor que enruta entre dos redes y da DHCP, y dos clientes.

**Material del enunciado:** `docs/originales/1765854_practica7.pdf` y el ejemplo `1765855_entrega7.5-red.mp4`.

**Lo que hice:**
- Tres clones de `cliente1` (`pasarela`, `servidor` y `cliente2`) con MAC fijas, de `00:01:01:01:01:01` a `00:06:06:06:06:06`.
- Las redes internas LAN10 (`192.168.10.0/24`) y LAN20 (`192.168.20.0/24`) se hicieron en UTM con argumentos extra de QEMU: sockets UDP en `127.0.0.1` (`-netdev dgram`) y un concentrador en `servidor` (`-netdev hubport`), para no depender del multicast de macOS y que la red funcione aunque el Mac no tenga conexión.
- `pasarela`: NAT hacia fuera con `iptables MASQUERADE` (guardado con `iptables-persistent`), `ip_forward` activado y SSH desde el anfitrión por el puerto 4444.
- `servidor`: `192.168.10.3` y `192.168.20.3`, enruta entre las dos redes y da DHCP en LAN20 con `isc-dhcp-server` (rango `.4`–`.199` y `.200` reservada para `cliente1` por su MAC).
- `cliente1` y `cliente2`: configuración temporal con `ifconfig`/`route` (guardada en `/root/red_temporal.sh`) y después por DHCP. Las cuatro tienen los nombres en `/etc/hosts`.

**Ficheros:**
- `notas.md`: la tabla de interfaces, MAC e IP de cada máquina, la configuración de cada una y los comandos de la demo en el orden del vídeo.
- `README.md`.
- Las cuatro máquinas en la Release.

## P8 — Gestión de servicios

NFS, Samba y LDAP sobre la red de la P7.

**Material del enunciado:** `docs/originales/1765857_practica8.pdf`, `1765858_files_ldap.tgz` (los LDIF del profesor), el vídeo `1765859_p8.3_ldap.mp4` y los ejemplos `1765860_entrega8.1-nfs.mp4`, `1765861_entrega8.2-samba.mp4` y `1765862_entrega8.4-ldap.mp4`.

**Lo que hice:**
- 8.1 NFSv4: el servidor exporta `/home` (montado en `/srv/nfs4/home`) a LAN20 con `no_root_squash`, y `cliente1` lo monta como su `/home`.
- 8.2 Samba: recurso `[publico]` de solo lectura sobre `/tmp` y los *homes* con `smbpasswd`.
- 8.3 OpenLDAP: `slapd` con base `dc=pablo,dc=pardo,dc=cotos`, los grupos y once usuarios del profesor, y `cliente1` autenticando contra LDAP (`libnss-ldapd`, `libpam-ldapd`, `nsswitch.conf` y `pam-auth-update`) con creación automática del *home* sobre NFS al entrar.

**Ficheros:**
- `base.ldif`, `group.ldif` y `people.ldif`: los LDIF del profesor adaptados a mi base.
- `comandos_demo_p8.pdf`: la chuleta de la demo.
- `notas.md` y `README.md`.
- Las máquinas `pasarela`, `servidor` y `cliente1` en la Release.

## Máquinas virtuales

Están en la [Release `maquinas-virtuales`](https://github.com/PabloPC05/administracion-sistemas-redes-usc/releases/tag/maquinas-virtuales). GitHub no admite ficheros de más de 2 GiB, así que las dos más grandes van partidas en trozos `.part00`, `.part01`. `SHA256SUMS` tiene la suma de cada fichero.

| Fichero(s) | Máquina | Prácticas | Qué tiene |
|------------|---------|-----------|-----------|
| `cliente1-base.ova` | cliente1 (VirtualBox) | P1 | Primer intento del cliente, 16 de septiembre. |
| `servidor-base.ova` | servidor (VirtualBox) | P1 | Primer intento del servidor, 16 de septiembre (las tres claves LUKS eran iguales; por eso se repitió). |
| `cliente1-practica1-final.ova` | cliente1 (VirtualBox) | P1 | El cliente entregado en la P1, con GRUB protegido (20 de septiembre). |
| `servidor-practica1-final.ova` | servidor (VirtualBox) | P1 | El servidor entregado en la P1, con LVM y LUKS (20 de septiembre). |
| `cliente1-p2.utm.tar.part00` + `.part01` | cliente1-p2 (UTM) | P2 | El clon de `cliente1` con escritorio, `ncftp`, `xsnow`, `gnuchess` y `deadbeef`. |
| `servidor-antiguo.utm.tar.part00` + `.part01` | servidor antiguo (UTM) | P1, P2, P5 | El servidor tal como quedó tras la P5: tres discos (100, 50 y 75 GB), siete volúmenes y arranque con una sola clave. Se llama «antiguo» porque en la P7 el nombre `servidor` pasó al clon nuevo. |
| `servidor-2.utm.tar` | servidor 2 (UTM) | P5 | Copia del servidor del 12 de noviembre, sin el tercer disco: por fechas y discos, el estado de antes de 5.2–5.5. |
| `cliente1.utm.tar` | cliente1 (UTM) | P1–P8 | El cliente de todo el curso: P4 (`at`, `cron`, `dump`), P6 (OTPW, cuotas, usuarios), cliente con IP fija en la P7 y cliente NFS, Samba y LDAP en la P8. |
| `servidor.utm.tar` | servidor (UTM) | P7, P8 | Clon de `cliente1`: router entre LAN10 y LAN20, DHCP, NFS, Samba y LDAP. |
| `pasarela.utm.tar` | pasarela (UTM) | P7, P8 | Clon de `cliente1`: NAT hacia fuera y SSH por el puerto 4444. |
| `cliente2.utm.tar` | cliente2 (UTM) | P7 | Clon de `cliente1`: cliente por DHCP. |

**Cómo usarlas:**
- Comprobar la descarga: `shasum -a 256 -c SHA256SUMS --ignore-missing` (en Linux, `sha256sum -c`).
- `.ova`: en VirtualBox, *Archivo → Importar servicio virtualizado*. Son máquinas con EFI.
- `.utm.tar`: `tar -xf cliente1.utm.tar` deja la carpeta `cliente1.utm`, que se abre con [UTM](https://mac.getutm.app/) en macOS. Las partidas se juntan al extraer: `cat servidor-antiguo.utm.tar.part* | tar -xf -`. Son x86_64 emulado: en un Mac con Apple Silicon van lentas, pero van.
- Fuera de UTM, los discos son qcow2 normales (`<máquina>.utm/Data/*.qcow2`) y sirven en QEMU o virt-manager con firmware UEFI (OVMF). `efi_vars.fd` son las variables EFI que usaba UTM. Si no arranca con variables nuevas, desde la shell UEFI: `fs0:\EFI\debian\shimx64.efi`.
- Los discos de las clonadas de `cliente1` (`servidor`, `pasarela`, `cliente2`) se llaman todos `cliente1.qcow2` porque se copiaron de él; cada uno es independiente.
- La red de la P7 y la P8 depende de los argumentos de QEMU guardados en el `config.plist` de cada máquina: las cuatro tienen que correr en el mismo anfitrión, en UTM, y se arrancan primero `pasarela` y `servidor` y luego los clientes. En otro programa hay que recrear LAN10 y LAN20 como redes internas.

**Estado y credenciales:**
- Cada disco está como lo dejé la última vez que usé la máquina. No van las instantáneas internas ni el estado de memoria guardado de UTM, solo el disco actual: el primer arranque es como después de un corte de luz.
- Usuario `pablo`: contraseña `pablo-12345`. Usuario `root`: `root-qwerty`. Son contraseñas de prácticas que no se usan en ningún otro sitio.
- Usuarios de LDAP (P8): la contraseña es el propio nombre (`pepe`/`pepe`), como en los ficheros del profesor. Los usuarios que crea `usuarios.py` en la P6 tienen claves aleatorias, apuntadas en `lista.txt`, en el `/home/pablo` local de `cliente1`. Ojo: desde la P8 `cliente1` monta como `/home` el del servidor por NFS y su partición `/home` local ya no se monta (su línea de `/etc/fstab` está comentada).
- `servidor-antiguo` cifra `/`, `/home`, `/var` y `/tmp` con LUKS y, desde la P5, solo pide la clave de `/` al arrancar. Las máquinas de la P1 piden tres claves distintas, como exigía el guion.
- **Los cuatro servidores cifrados (`servidor-base`, `servidor-practica1-final`, `servidor-antiguo` y `servidor-2`) no se pueden arrancar**: no conservo sus claves LUKS. Quedan como registro de las P1, P2 y P5. El resto de máquinas, incluido el `servidor` de la P7 y la P8, no tiene cifrado.

## Material del Campus: `docs/`

- `originales/`: los 43 recursos de la página del curso, descargados el 7 de septiembre de 2026 con `scripts/descargar_originales.py`. El número delante de cada nombre es el identificador del recurso en el Campus. Son los ocho guiones `practicaN.pdf`, los 24 vídeos del profesor (de instalación y ejemplos de lo que hay que enseñar en cada entrega), los ficheros de prueba de cada práctica, los apuntes, `1765809_ejemplos_plagios_detectados.pdf` y `1765811_ejemplos_de_preguntas_de_examen.txt` (qué entra en el examen y preguntas de ejemplo). `manifest.json` da de cada uno el tamaño, la SHA-256 y la URL de origen.
- `extraidos/`: el texto de cada guion con `pdftotext`. Los acentos salen separados (`pr´ actica`) porque así están en los PDF.
- `transcripciones/`: transcripciones automáticas con [faster-whisper](https://github.com/SYSTRAN/faster-whisper), en `.txt` con marcas de tiempo y en subtítulos `.srt`:
  - de los tres vídeos de ejemplo de la P6, con `frames/`: fotogramas de esos vídeos (el número es el segundo del vídeo), para leer los comandos que teclea el profesor;
  - `clase/`: dos clases grabadas, `clase_situm` (la explicación de la P7 y la P8) y `clase_emprendia` (teoría de redes). Son automáticas y tienen muchos errores de reconocimiento.
- `objetivo.md`, `prerrequisitos.md`, `inventario.md` y `transcripcion.md`: la planificación del 7 de septiembre (qué pedía cada práctica, qué hacía falta instalar y cómo transcribir). Se conservan como se escribieron.

## Scripts de apoyo: `scripts/`

- `descargar_originales.py`: descarga los recursos del Campus Virtual de la USC con una sesión iniciada y escribe `docs/originales/manifest.json`. Usa el paquete `mcp_usc` de mi servidor MCP del Campus, que hoy vive en [`campus-usc`](https://github.com/PabloPC05/campus-usc), y necesita una cuenta de la USC.
- `transcribir_videos.py` y `requirements-transcribe.txt`: transcriben vídeos en local con `ffmpeg` y faster-whisper. Uso en `docs/transcripcion.md`.

## Lo que no está

- **Las grabaciones de audio de las clases** (`p7-redes/grabaciones-clase/`): llevan la voz del profesor y de compañeros. Sí están sus transcripciones.
- La ISO de Debian: se descarga de [debian.org](https://www.debian.org/distrib/netinst).
- `p2-cliente` y `p2-servidor`, que aparecían junto a estas en UTM, son de la práctica 2 de Redes, no de ASR.
