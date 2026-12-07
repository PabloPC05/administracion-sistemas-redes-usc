# P1 — notas de ejecución (Pablo Pardo Cotos)

## Reinicio solicitado — 17 de septiembre de 2026

- Se apagó ordenadamente el cliente anterior mediante ACPI. Se retiraron ambas VM anteriores del registro de VirtualBox **sin borrar sus archivos**.
- Las configuraciones anteriores siguen en `C:/Users/pablo/VirtualBox VMs/cliente1/cliente1.vbox` y `C:/Users/pablo/VirtualBox VMs/servidor/servidor.vbox`; las copias `cliente1-base.ova` y `servidor-base.ova` se conservan. El usuario aclaró que las tres claves del servidor anterior eran iguales: ese requisito NO estaba satisfecho.
- Las VM activas nuevas están en `C:/Users/pablo/VirtualBox VMs/ASR-desde-cero-20260917/`: `cliente1` (UUID `8ae1b52a-a85c-4c17-ad45-545654dba5cb`) y `servidor` (UUID `87cd18d4-40f1-484a-b4a0-8e9969bc97c2`).
- Ambas: Debian13_64, 2048 MB RAM, 1 CPU, EFI, NAT, ISO directa en IDE, sin instalación desatendida. Discos SATA VDI dinámicos nuevos y vacíos: cliente 50 GiB; servidor 100 + 50 GiB.
- ISO utilizada: `C:/Users/pablo/Downloads/debian-13.7.0-amd64-netinst.iso`. El guion propone 13.6.0 como probada y permite otras versiones.
- Estado nuevo: Debian no instalado; no hay cuentas, particiones, LVM ni contraseñas configuradas. Continuar en 1.1, página 2: «Una vez hecha la configuración arrancamos la máquina virtual», paso 1, elegir **Install**. Para el servidor, continuar en 1.2, paso 2.
- `bitacora.html` y las secciones siguientes conservan el historial y las instrucciones del primer intento; no representan instalaciones realizadas en estas nuevas VM.

Guion: `docs/originales/1765813_practica1.pdf` / texto en `docs/extraidos/p1.txt`.
Vídeos: `p1.1_cliente`, `p1.2_servidor`, `p1.9_backups` + `entrega1.*`
(transcripciones locales en `docs/transcripciones/`, no versionadas).
Límite T1: 25-sep 14:00. Entrega = demo en vivo en clase, nada por Campus.

## Datos propios (usar en TODO)
- Dominio: `pablo.pardo.cotos` — usuario: `Pablo Pardo Cotos`, cuenta `pablo`
- VG LVM servidor: `pablo_pardo_cotos` (el guion extraído muestra espacios,
  pero LVM no admite espacios y el vídeo `p1.2` dice "separado por barras bajas")
- MVs: `cliente1`, `servidor`. Sin proxy (este PC no es red cableada USC;
  si se instala desde la USC por cable: `http://proxy2.usc.es:8080/`).

## ISO (verificada 2026-09-08, local sin versionar)
- `debian-13.6.0-amd64-netinst.iso` (755 MB, raíz del repo, ignorada por git)
- SHA256 `65273beed27b2df543b68b65630ba525cfbad8df2b12035732b2dff87d6664e7`
  = coincide con `SHA256SUMS` oficial de cdimage.debian.org. No re-descargar.

## 1.1 Cliente (2p) — runbook
VM: Linux/Debian 13 (64-bit), 2 GB RAM, 1 CPU, **EFI activado**,
disco 50 GB, ISO en lector óptico. **Instalación atendida/manual**
(desmarcar "unattended" si VirtualBox lo ofrece).
Instalador `Install` (texto, no gráfico): idioma español, país España,
teclado español → hostname `cliente1`, dominio `pablo.pardo.cotos` →
clave root → usuario `Pablo Pardo Cotos`, cuenta `pablo` →
zona península → **Guiado - todo el disco + Separar /home** →
réplica España, sin proxy → software: **solo "Utilidades estándar"**
(desmarcar entorno de escritorio y GNOME con espacio) →
**GRUB en /dev/sda** → reiniciar → entrar como `pablo`, `su -`.
Apagar siempre con `poweroff` (o menú VirtualBox), nunca a lo bruto.

## 1.2 Servidor (6p) — runbook
VM `servidor`: 2 GB RAM, EFI, disco1 100 GB + añadir disco2 50 GB (SATA),
ISO en IDE. Mismo flujo instalador (hostname `servidor`, mismo dominio).
**Particionado Manual**:
- sda: tabla nueva → 512 MB `Partición del sistema EFI` → 512 MB ext4
  `/boot` **con marca arranque** (`/boot` fuera de LVM) → resto como PV LVM.
- sdb: tabla nueva → todo como PV LVM.
- VG `pablo_pardo_cotos` con sda3 + sdb1. LVs: `homevol` 30G, `swapvol` 2G,
  `rootvol` 20G, `usrvol` 40G, `varvol` 40G, `tmpvol` resto (~28G).
- Cifrar: homevol/rootvol/varvol = **contraseña, borrar NO**;
  swapvol = **clave aleatoria, borrar NO**.
  **3 contraseñas DISTINTAS** (p. ej. difieren en 1 letra: …H/…R/…V);
  pedirán cada una 2 veces. No seguir sin las 3 puestas.
- Formato/montaje en la **última línea** de cada volumen cifrado
  (los cifrados muestran 4 líneas, los no cifrados 2):
  homevol btrfs `/home`, rootvol ext4 `/`, swapvol intercambio,
  tmpvol ext3 `/tmp`, usrvol ext4 `/usr`, varvol XFS `/var`.
- Finalizar, réplica + proxy igual que cliente, software: solo utilidades
  estándar (quitar escritorio **y servidor de impresión**), GRUB `/dev/sda`.
- Arranque: introducir las 3 claves. **Ignorar** el warning
  `cryptsetup WARNING: .../swapvol ... assuming default (plain)` (la swap
  se configura desde `/`, aún sin descifrar). Esperar a que acabe de pintar
  mensajes antes de meter la siguiente clave.

## 1.3 GRUB en cliente (2p) — pasos exactos (dentro de la MV, como root)
1. **Snapshot/backup antes** (1.3 puede dejar la MV sin arranque).
2. Añadir superusuario al final de `/etc/grub.d/40_custom`
   (conservar la cabecera `#!/bin/sh` + `exec tail...`):
   `set superusers="pablo"`
   Añadir también `export superusers`, para propagar la protección a submenús.
3. Generar el hash con `grub-mkpasswd-pbkdf2`. Su salida es texto informativo,
   no una directiva lista para GRUB. Incorporar únicamente el hash en una línea
   `password_pbkdf2 pablo HASH_COMPLETO` al final de `40_custom`.
   No dejar los mensajes del programa como instrucciones de GRUB.
   Si se usa la redirección `>>` del guion, las preguntas quedan ocultas y hay
   que limpiar después el texto añadido y convertirlo en esa directiva.
   Las claves y hashes NO se guardan en este repo.
4. En `/etc/grub.d/10_linux`, añadir `--unrestricted` **solo** a la línea
   que genera la entrada principal, dentro de la rama `type = simple`
   (arranque normal sin clave). Inspeccionar el archivo real: contiene variables
   como `$title` y `$os`, no necesariamente el título literal Debian GNU/Linux.
   No tocar el `submenu 'Advanced options...'` ni las líneas de edición:
   con `superusers` definido, todo lo no marcado exige usuario+clave.
5. `update-grub`, comprobar con `grub-script-check /boot/grub/grub.cfg` y
   revisar las entradas generadas. Reiniciar para probar arranque normal,
   opciones avanzadas, edición con `e` y consola con `c`, antes de autenticarse
   o en arranques separados para evitar que una sesión autenticada altere la prueba.
   Referencia: https://www.gnu.org/software/grub/manual/grub/html_node/Authentication-and-authorisation.html
   Corrección documental del 2026-09-19; no implica que se haya aplicado en la VM.

## Backups (obligatorio antes/después de cada avance)
- Snapshot: nombre+descripción; varios por MV; al restaurar **desmarcar**
  "crear snapshot del estado actual" salvo que se quiera.
- Export to OCI/OVA (MV **apagada**): Fichero → Exportar; ~1 GB por MV.
  Es lo más fiable (el snapshot puede corromperse). Ver `p1.9_backups`.

## Demo en clase — checklist (copiado de los vídeos `entrega1.*`)
- **1.1**: entrar como `pablo` → `dnsdomainname` (= `pablo.pardo.cotos`) →
  `df -h` (sda2 sistema, sda1 EFI+arranque, sda4 `/home`).
- **1.2**: arrancar pidiendo las **3 claves** → `pablo` → `su -` →
  `dnsdomainname` → `vgs` (VG propio, 2 PV, 6 LV) → `lvs` (home/root/swap/tmp/usr/var) →
  `ls /dev/mapper` (6 LV + 4 `_crypt`: home, root, swap, var) →
  `free -h` (~1,9G RAM) → `df -hT` (root ext4 20G `/`, usr ext4 40G `/usr`,
  tmp ext3 `/tmp`, var XFS 40G `/var`, home btrfs 30G `/home`, sda2 `/boot`, sda1 EFI).
- **1.3**: arranque normal entra **sin clave** → `reboot` → pulsar `e`:
  pide usuario (fallarlo vuelve al menú) → 2ª línea + Enter: pide usuario
  (fallarlo vuelve) → con usuario+clave correctos abre submenú (recovery entra) →
  `dnsdomainname` dentro.

## Problemas conocidos (guion §resolución)
Pantalla negra tras crash → apagar del todo y reintentar; si persiste,
GRUB → avanzadas → recovery → Ctrl-D o clave root. Sin red durante la
instalación → seguir sin red y luego fijar `sources.list` (trixie) y
`/etc/apt/apt.conf` con el proxy si toca. Sin GRUB en cliente →
Rescue mode desde la ISO → shell en /dev/sda1 → `grub-install /dev/sda`.
En servidor, rescate con `cryptsetup luksOpen` de root+var, montajes y
`chroot` (ver guion p.10). Docker/Hyper-V rompe VirtualBox.

## Estado
- [x] ISO 13.6.0 descargada y verificada (SHA256 OK)
- [x] Runbook + checklist demo listos (este fichero)
- [ ] cliente1 instalada + snapshot/export
- [ ] servidor instalado (3 claves al arranque) + snapshot/export
- [ ] GRUB 1.3 configurado y probado (3 casos) + snapshot/export

## Revision parcial del servidor nuevo — 2026-09-19
- Revision de solo lectura mediante VBoxManage showvminfo/showmediuminfo y captura de la consola en ejecucion.
- Confirmados: EFI, 2048 MB RAM, discos de 102400 y 51200 MB, unidad optica vacia, Debian arrancado como servidor.
- Consola: dnsdomainname = pablo.pardo.cotos; free -h = 1,9 GiB RAM y 1,9 GiB swap.
- df -hT: / ext4 en rootvol_crypt; /home btrfs en homevol_crypt; /var xfs en varvol_crypt; /usr ext4 en usrvol; /tmp ext3 en tmpvol; /boot ext4 en sda2; /boot/efi vfat en sda1.
- ls /dev/mapper: seis LV y cuatro mapas cifrados (home, root, swap, var); tmp y usr sin mapa cifrado.
- vgs y lvs no encontrados en la sesion de pablo; lsv es una errata. Pendiente repetir vgs/lvs tras su - para comprobar el PATH administrativo y resultados.
- No se ha observado en esta auditoria el arranque solicitando tres claves distintas, ni verificado crypttab (swap aleatoria), nombre completo del usuario o backup actualizado. No se declara completo el apartado 1.2.

## GRUB cliente1 — 2026-09-19
- Instantanea existente comprobada: Backup (f574d5eb-9f3d-4642-aeb9-2299b07d7cee).
- Revisada visualmente la linea 142 de /etc/grub.d/10_linux: entrada principal con --unrestricted antes de ${CLASS}.
- Ejecutado update-grub mediante teclado virtual de VBoxManage; termina en done y vuelve al prompt. Aviso informativo de os-prober desactivado.
- Ejecutado grub-script-check /boot/grub/grub.cfg: retorna al prompt sin errores.
- Pendiente prueba funcional tras reiniciar: normal sin clave; avanzadas, e y c con autenticacion. No se declara terminada la entrega 1.3.

- Cambio posterior de clave de GRUB: guardada copia /root/40_custom.antes-cambio-clave dentro de cliente1; sustituida la directiva password_pbkdf2 de pablo por el hash recien generado en /root/clave-grub.txt. update-grub termina en done y grub-script-check sin errores (marcador GRUB_ACTUALIZADO_SINTAXIS_OK). Pendiente prueba de autenticacion tras reiniciar. Sin credenciales ni hashes en estas notas.

## Cierre de sesion y copia del cliente — 2026-09-19
- Observado editor de GRUB tras prueba de e, submenu de opciones avanzadas y consola grub_es> tras prueba de c. Usuario confirma arranque normal hasta cliente1 login y dominio correcto. Las solicitudes de credenciales se probaron guiando al usuario; no se capturaron todas directamente.
- Exportacion presente: cliente1-practica1-final.ova, 756144640 bytes. No se ha probado restauracion/importacion.
- El backup servidor-base.ova es del 16/09, anterior a la reinstalacion: no sustituye a una exportacion actualizada del servidor.
- Pendiente para cerrar P1: confirmar tres claves distintas al arrancar servidor, revisar vgs/lvs como root y exportar servidor actual. Preparar demostracion de 1.1, 1.2 y 1.3 segun guion.

## Verificacion LVM final del servidor
- Usuario confirma que el arranque solicita las tres contraseñas de cifrado.
- Observados vgs/lvs ejecutados como root: VG pablo_pardo_cotos, 2 PV, 6 LV, VSize <149,04 GiB, VFree 0.
- LV: homevol <27,94 GiB; rootvol 18,62 GiB; swapvol <1,86 GiB; tmpvol <26,12 GiB; usrvol 37,25 GiB; varvol 37,25 GiB. Coherentes con los tamaños decimales del guion.
- Resuelta la comprobacion pendiente de vgs/lvs. Pendiente copia final actualizada del servidor y demostracion en clase.

## Copias finales y preparacion de entrega
- Confirmada servidor-practica1-final.ova: 1073147904 bytes. Cliente final tambien presente. No se ha probado su restauracion.
- Instalacion y configuracion de P1 completadas segun las revisiones y pruebas guiadas registradas. Queda preparar y realizar la demostracion en clase de los tres apartados. Las entregas las realiza el alumno.
- Correccion de la comprobacion de la copia del servidor: el OVA seguia creciendo durante la revision (de 1073147904 a 1203229696 bytes); la exportacion no estaba finalizada. Pendiente validar el archivo completo con ambos discos y manifiesto al terminar. No considerar el error de tar sobre el archivo en escritura como prueba de corrupcion definitiva.

- Exportacion final del servidor terminada: 1844041216 bytes. Archivo OVA legible con OVF, NVRAM, dos VMDK y manifiesto. Verificadas todas las sumas del manifiesto: correctas. No se ha probado importacion/restauracion. Queda la demostracion/entrega por el alumno.

## Limpieza acotada del cliente — 2026-09-20
- A peticion del usuario, comprobados con ls -l y eliminados con rm -v cinco archivos auxiliares en /root: clave-grub.txt, 40_custom.antes, 40_custom.antes-cambio-clave, 40_custom.nuevo y 10_linux.antes.
- Confirmadas en consola las cinco eliminaciones. No se modificaron archivos activos de /etc/grub.d ni /boot/grub, historiales, logs, instantaneas o exportaciones OVA. El servidor no fue modificado. Las exportaciones existentes mantienen su contenido previo.

## Historial del cliente — 2026-09-20
- Por peticion expresa del usuario, eliminadas selectivamente 12 entradas de intentos fallidos y correcciones de erratas del historial Bash de root en cliente1. Revisadas previamente con history; posiciones originales: 2,3,4,7,8,9,10,13,14,15,16,22. Guardado mediante history -w y verificado con history.
- Conservados los comandos validos de configuracion/verificacion de GRUB, el cambio automatizado de contraseña y las propias operaciones de limpieza. No se alteraron logs del sistema, historial de pablo, servidor, configuraciones activas ni exportaciones existentes.

## Renovacion de instantaneas — 2026-09-20
- A peticion del usuario, apagado ordenado de cliente1 mediante ACPI; comprobadas ambas maquinas en poweroff.
- Creada instantanea Practica1-actual-20260920 en servidor: 34782a4e-ad05-4697-b374-33a40e5ae14b.
- Creada instantanea Practica1-actual-20260920 en cliente1: 0b990fbb-2549-45e0-96bf-340057043979.
- Eliminada por VBoxManage la antigua instantanea Backup del cliente: f574d5eb-9f3d-4642-aeb9-2299b07d7cee. El servidor no tenia instantaneas anteriores.
- Exportaciones OVA existentes conservadas sin cambios; renovar instantaneas no actualiza las exportaciones.

## Exportaciones actualizadas — 2026-09-20
- Exportadas ambas maquinas apagadas con VBoxManage export --ovf20 --manifest a carpeta temporal externa al repositorio.
- Verificadas todas las sumas de ambos manifiestos: correctas. Cliente con un disco VMDK; servidor con dos discos VMDK.
- Sustituidas las exportaciones finales anteriores manteniendo sus rutas y nombres cliente1-practica1-final.ova y servidor-practica1-final.ova.
- Instantaneas actuales renombradas Backup en ambas maquinas. Las exportaciones reflejan el estado actual; no implican ausencia de historiales o registros. No se realizo prueba de importacion.
