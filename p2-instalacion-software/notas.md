# P2 — notas (TODO en MV; vídeos transcritos)

Guion: `docs/originales/1765823_practica2.pdf` / `docs/extraidos/p2.txt`.
Límite T2: 2-oct 14:00. Entrega: demo en clase + fichero txt con comandos dpkg
+ conservar .deb/.tar.gz generados (no borrarlos).

## 0. SSH previo (imprescindible para todo lo demás)
MV apagada → Red → Avanzadas → Port forwarding:
cliente1 `guestssh TCP 127.0.0.1 2222 → 22`, servidor `guestssh … 3333 → 22`.
En cada MV: `apt-get install openssh-server`. Desde el PC:
`ssh -p 2222 usuario@localhost` (cliente) / `-p 3333` (servidor);
ficheros con `sftp -P …` (`put/mput`). Trabajar por ssh (copiar-pegar).

## 2.1 dpkg servidor (2p) → guardar comandos en fichero txt
`dpkg -l 'b*s'` (empiezan por b, acaban en s; 1ª líneas explican letras);
`dpkg -S /usr/bin/yes`; `dpkg-reconfigure tzdata`;
`wget <URL ftp.es.debian.org>/pool/main/…/why3_…_amd64.deb` → `dpkg -i` (falla
dependencias) → `dpkg -l why3` / `dpkg -s why3` (dependencias) /
`dpkg -L why3` (ficheros) → `dpkg --purge why3`.

## 2.2 APT servidor (2p) — demo `entrega2.2`
`apt-get update && apt-get upgrade`; `apt-get -f install`;
`apt-cache search ssh-server` (paquete openssh-server);
`apt-get install openssh-server vim net-tools nedit`.
Demo: `cat fichero-dpkg`, `sftp -P 3333` + `mput` del fichero PC→servidor,
`ssh -p 3333`, `su -`, `vgs` (VG `pablo_pardo_cotos`).

## 2.3 APT cliente (3p)
Añadir `contrib non-free` a la 1ª línea de `sources.list` (binarios);
update+upgrade; instalar vim net-tools nedit + openssh-server.
Clonar cliente1 y seguir en el clon (lo pesado va aquí; borrarlo al final):
Firefox Debian (`apt-cache search firefox` → `firefox-esr` o similar);
X11 `xorg` + `xfce4` + `xdm`; `systemctl start xdm` (reiniciar para entrar;
`xdm` no muestra caja de usuario: teclear nombre+clave igual) y luego
`systemctl disable xdm`. `ncftp`: `apt-get source --compile ncftp`
(falla) → `apt-get build-dep ncftp` → repetir → `dpkg -i` del .deb.
`xsnow-3.8.5-1.fc43.x86_64.rpm` (en `docs/originales/`): `apt-get install alien`
→ `alien xsnow….rpm` → `dpkg -i` del .deb → `dpkg -L xsnow` (ruta binario) →
`ldd <bin>` (librerías `not found`) → `apt-cache search <lib>` e instalar.

## 2.4 gnuchess (2p)
Descargar `gnuchess-6.2.9.tar.gz` (gnu.org), `apt-get build-dep gnuchess`,
descomprimir, `./configure && make && make install`;
`which/whereis gnuchess`, `ldd $(which gnuchess)`.

## 2.5 deb-multimedia (1p) — demo `entrega2.5`
`lsb_release -a` (trixie) → añadir URI de deb-multimedia.org (trixie, non-free)
a sources.list → `wget` + `dpkg -i deb-multimedia-keyring_2024.9.1_all.deb`
→ `apt-get update` → `apt-cache policy` (ver repo) → `apt-get install deadbeef`.
Demo (por ssh): `dnsdomainname`, `systemctl status xdm`,
`whereis firefox ncftp gnuchess xsnow deadbeef`, `xsnow -v`,
`ldd <xsnow>`, `apt-cache policy`, `ls` del dir con ncftp/xsnow/gnuchess,
`su -` para verlo (los .deb están en root).

## Estado
- [x] Runbook + demos (este fichero, de guion + transcripciones)
- [ ] 2.1–2.5 en MVs + fichero dpkg + conservar .debs + snapshot

## Diagnóstico SSH — 28/09/2026

- `VBoxManage showvminfo cliente1 --machinereadable` y equivalente para
  `servidor`: ambas encendidas, adaptador NAT y reglas correctas
  `127.0.0.1:2222 → 22` / `127.0.0.1:3333 → 22`.
- En la consola del cliente: `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`.
  Huella contrastada con la conexión SSH desde Windows: coincide.
- En Windows: copia previa de `~/.ssh/known_hosts` en
  `known_hosts.asr-backup-20260928-202211`; retirada de las entradas antiguas
  con `ssh-keygen -R "[localhost]:2222"` y
  `ssh-keygen -R "[127.0.0.1]:2222"`; registrada la clave verificada.
- Cliente: `systemctl is-enabled ssh` devuelve `enabled`. La prueba SSH con
  `BatchMode=yes` y `StrictHostKeyChecking=yes` valida la identidad y alcanza
  la autenticación; termina en `Permission denied` porque no se proporciona
  contraseña. Falta comprobar el inicio de sesión interactivo por el alumno.
- Usar `ssh -p 2222 pablo@127.0.0.1` o `ssh -4 -p 2222 pablo@localhost`:
  en la prueba, `localhost` sin forzar IPv4 rechazó la conexión.
- Servidor: el alumno desbloqueó `rootvol_crypt` y `homevol` e inició sesión.
  Se contrastó la huella ED25519 desde su consola con la conexión por el
  puerto 3333 y se registró para `127.0.0.1` y `localhost`; no había entradas
  previas para ese puerto. `systemctl is-enabled ssh` devuelve `enabled`.
  La prueba con `StrictHostKeyChecking=yes` valida la identidad y alcanza la
  autenticación; pendiente el inicio de sesión SSH con contraseña del alumno.
- Conexión al servidor: `ssh -p 3333 pablo@127.0.0.1`. Ambos servicios SSH
  responden. No se han modificado discos ni configuraciones de las MVs.

### Ensayo de DPKG en cliente1
El alumno confirma desde root@cliente1 la ejecución de dpkg -l why3 y
dpkg -s why3: versión 1.8.0-2+b1 amd64, estado iU / install ok unpacked.
La sección Depends muestra las dependencias declaradas, no únicamente las
ausentes. Pendiente listar archivos y purgar el paquete en el cliente, y
realizar el apartado 2.1 en servidor, que es la máquina exigida por el guion.
El registro comandos-dpkg.txt recoge comandos ejecutados; no acredita aún
la realización del apartado en servidor.

### DPKG confirmado en servidor
El alumno aporta salida desde root@servidor: dpkg -l why3 devuelve iU,
versión 1.8.0-2+b1 amd64. Ejecutó dpkg -S why3 (S mayúscula), que busca
propietarios de rutas coincidentes. Pendiente confirmar dpkg -s why3 para
estado/dependencias, dpkg -L why3 para archivos y dpkg --purge why3.

Confirmado en servidor: dpkg -s why3 devuelve Status: install ok unpacked
y muestra Depends con las dependencias obligatorias del paquete.

### APT en servidor (2.2)
El alumno confirma haber ejecutado apt-get update, apt-get upgrade y
apt-get -f install. No se han aportado las salidas para verificar el resultado.
Sigue pendiente confirmar explícitamente dpkg -L why3 y dpkg --purge why3.

Confirmado desde root@servidor: apt-cache search ssh-server muestra
openssh-server entre los resultados, identificando el paquete solicitado.

### Confirmación final del apartado 2.1 en servidor
El alumno confirma haber realizado todos los pasos de DPKG en servidor,
incluidos los tres primeros comandos, dpkg -L why3 y dpkg --purge why3.
Esta confirmación resuelve los pendientes anteriores sobre esos comandos.
comandos-dpkg.txt queda con los ocho comandos de DPKG, sin repeticiones
ni comandos de APT. Estos últimos permanecen registrados en estas notas.

### Transferencia del registro DPKG
El alumno confirma haber transferido la versión final de comandos-dpkg.txt
desde Windows al servidor mediante estos comandos:
```text
sftp -P 3333 pablo@127.0.0.1
mput C:/Users/pablo/Universidad/ASR/p2-instalacion-software/comandos-dpkg.txt
bye
```
Pendiente verificar el contenido en /home/pablo/comandos-dpkg.txt y mostrar
vgs desde una sesión SSH en servidor para completar la comprobación de 2.2.

### Comprobación de la demostración 2.2
El alumno aporta la salida desde root@servidor:
- cat /home/pablo/comandos-dpkg.txt muestra los ocho comandos de DPKG.
- vgs muestra el grupo propio pablo_pardo_cotos: 2 PV, 6 LV, 0 snapshots,
  atributos wz--n-, tamaño <149,04g y espacio libre 0.
Quedan verificadas la presencia y el contenido del archivo en servidor y
la salida de vgs. Falta confirmación explícita de la instalación de
vim, net-tools y nedit antes de dar por completado todo el apartado 2.2.

### Cierre del apartado 2.2
Comprobación aportada desde root@servidor:
```bash
dpkg -l openssh-server vim net-tools nedit
```
Los cuatro paquetes muestran ii (instalados y configurados):
- nedit: 1:5.7-5+b1 amd64.
- net-tools: 2.10-1.3 amd64.
- openssh-server: 1:10.0p1-7+deb13u4 amd64.
- vim: 2:9.1.1230-2 amd64.
Esta salida resuelve la duda anterior sobre su instalación. Apartado 2.2
completado según las confirmaciones y salidas aportadas por el alumno;
la entrega/demostración ante el profesor sigue correspondiendo al alumno.

### Apartado 2.3 - Inicio en cliente1
El alumno confirma haber editado /etc/apt/sources.list con nano, añadiendo
contrib non-free a la primera línea deb activa, conservando main y
non-free-firmware. Confirma también apt-get update y apt-get upgrade.
No ha aportado las salidas de estos dos comandos.
Comandos ejecutados según confirmación:
```bash
nano /etc/apt/sources.list
apt-get update
apt-get upgrade
```

### Apartado 2.3 - Clon y Firefox
El alumno confirma haber completado la clonación del cliente y la instalación
de Firefox ESR en el clon mediante apt-get install firefox-esr como root.
Antes intentó apt-cache install firefox-esr, que devolvió Operación inválida:
install. Se explicó que apt-cache consulta y apt-get install instala.
No se ha aportado la salida final de instalación. Pendiente instalar xorg,
xfce4 y xdm según el punto 6 del guion.

### Apartado 2.3.6 - Instalación del entorno gráfico
El alumno confirma que apt-get install xorg xfce4 xdm ha terminado en el
clon del cliente tras seleccionar xdm como gestor de sesiones.
Pendiente iniciar xdm con systemctl, reiniciar para acceder al escritorio
y deshabilitar su inicio automático según el guion.

### Comprobación del entorno gráfico tras reiniciar
El alumno confirma haber reiniciado el clon y ver el entorno gráfico en
la ventana de VirtualBox. No ha confirmado ejecutar systemctl start xdm.
Pendiente deshabilitar el arranque automático de xdm según el punto 2.3.6.

### Intento de deshabilitar xdm
El alumno ejecutó systemctl disable xdm en el clon. La salida muestra
sincronización con systemd-sysv-install y advierte que la unidad no tiene
configuración [Install]. No se considera confirmado que el arranque gráfico
haya quedado deshabilitado; pendiente inspeccionar el estado y la unidad.

Diagnóstico confirmado por el alumno: systemctl is-enabled xdm devuelve
static. systemctl cat xdm muestra /usr/lib/systemd/system/xdm.service con
secciones [Unit] y [Service], sin [Install], y ExecStart=/usr/bin/xdm -nodaemon.
No se da por desactivado el inicio gráfico. Se propone usar el objetivo
multi-user.target como arranque predeterminado; pendiente de ejecución.

### Arranque en modo texto configurado
El alumno confirma en el clon:
```bash
systemctl set-default multi-user.target
systemctl get-default
```
El primer comando crea default.target apuntando a multi-user.target;
el segundo devuelve multi-user.target. Queda configurado el siguiente
arranque sin entorno gráfico mediante la alternativa de los apuntes
(página impresa 21), dado que xdm.service es static y no tiene [Install].
No se ha verificado todavía mediante un nuevo reinicio.

### Apartado 2.3.7 - Primer intento de compilar ncftp
Salida aportada por el alumno en el clon, desde root@cliente1:
```bash
apt-get source --compile ncftp
```
Las fuentes ncftp_3.2.7-1.dsc, ncftp_3.2.7.orig.tar.xz y
ncftp_3.2.7-1.debian.tar.xz ya estaban descargadas. El intento falla antes
de compilar: dpkg-source: not found. APT indica comprobar que dpkg-dev
esté instalado. Pendiente instalar las herramientas y dependencias de
compilación, repetir el comando e instalar el .deb generado.

### Comprobación de XDM — 29/09/2026
El alumno confirma haber ejecutado systemctl start xdm y consultado
systemctl status xdm en el clon. Indica que el estado muestra running.
Queda confirmado el inicio manual del gestor gráfico solicitado en 2.3.6.
El arranque predeterminado sigue configurado como multi-user.target;
no se ha aportado una prueba de reinicio posterior a ese cambio ni una
confirmación explícita de acceso al escritorio con el usuario pablo.

### Acceso al escritorio confirmado — 29/09/2026
El alumno confirma haber iniciado sesión con pablo en el entorno gráfico
del clon mediante la ventana de VirtualBox. Queda verificado el acceso
al escritorio, además del estado running de xdm ya confirmado.
Apartado 2.3.6 cubierto con la alternativa documentada de arranque en modo
texto mediante multi-user.target; no se ha probado aún un reinicio después
de cambiar ese objetivo predeterminado.

### Diagnóstico de conectividad APT — 29/09/2026
El alumno indica que APT queda conectando a deb.debian.org. Antes ejecutó
apt-get build-dep dpkg-dev; se aclaró que el paquete objetivo es ncftp.
Revisión del anfitrión: cliente1-p2 encendido, nic1=nat, cable conectado y
regla 127.0.0.1:2222 hacia 22. Primera petición HTTP desde Windows agotó
8 segundos resolviendo DNS; una consulta posterior resolvió el nombre y
las peticiones HTTP IPv4 e IPv6 devolvieron 200 OK. No se ha identificado
todavía la causa dentro del invitado; no se han cambiado ajustes de red.

### Conectividad recuperada — 29/09/2026
Tras desconectar las VPN, el alumno repite en el clon:
```bash
wget --spider -T 10 -t 1 http://deb.debian.org/debian/
```
La salida resuelve deb.debian.org a 151.101.134.132 y 2a04:4e42:1f::644,
conecta por IPv4 al puerto 80 y recibe HTTP 200 OK. La prueba confirma
DNS y acceso HTTP operativos en ese momento. El cambio observado apunta
a una relación con las VPN, sin identificar cuál ni su causa concreta.
No fue necesario aplicar el cambio propuesto de NAT DNS host resolver.
Se retoma 2.3.7: apt-get build-dep ncftp y después compilar las fuentes.

### Compilación de ncftp completada — 29/09/2026
Tras confirmar la ejecución de apt-get build-dep ncftp y repetir
apt-get source --compile ncftp, el alumno aporta la salida completa:
dpkg-deb genera ncftp_3.2.7-1_amd64.deb y
ncftp-dbgsym_3.2.7-1_amd64.deb. La consulta ls ncftp*.deb confirma
ambos archivos en /root. Las advertencias de Autoconf y los errores
marcados como no tiene efecto no impidieron generar los paquetes.
Pendiente instalar ncftp_3.2.7-1_amd64.deb con dpkg -i y verificar
el estado con dpkg -l ncftp. Conservar fuentes y paquetes para la demo.

### Instalación de ncftp confirmada — 29/09/2026
El alumno confirma que dpkg -i ncftp_3.2.7-1_amd64.deb terminó correctamente
y dpkg -l ncftp muestra ii. Apartado 2.3.7 completado según su confirmación.
Se deben conservar los paquetes generados y el directorio de fuentes.

### Apartado 2.3.8 - Alien
El alumno confirma haber ejecutado apt-get install alien en el clon.
Pendiente transferir el RPM de xsnow de los recursos de la asignatura,
convertirlo a DEB, instalarlo y comprobar sus bibliotecas y ejecución.

### RPM de xsnow transferido al clon
El alumno confirma la transferencia mediante SFTP al puerto 2222:
```text
sftp -P 2222 pablo@127.0.0.1
mput C:/Users/pablo/Universidad/ASR/docs/originales/1765827_xsnow-3.8.5-1.fc43.x86_64.rpm
bye
```
Destino esperado: /home/pablo/1765827_xsnow-3.8.5-1.fc43.x86_64.rpm.
Pendiente conversión con alien; no se ha confirmado aún el nombre del DEB generado.

### Apartado 2.3.8 - Conversión y localización de xsnow
El alumno confirma la conversión con alien --to-deb del RPM transferido
y la presencia de un DEB mediante ls xsnow*.deb, sin aportar su nombre exacto.
Tras indicarle dpkg -i xsnow*.deb, aporta la salida de dpkg -L xsnow
desde /home/pablo en el clon: el ejecutable figura en /usr/bin/xsnow.
Pendiente comprobar bibliotecas con ldd /usr/bin/xsnow y verificar
la ejecución gráfica. No se ha aportado la salida de dpkg -i.

### Bibliotecas pendientes de xsnow
El alumno aporta ldd /usr/bin/xsnow desde el clon. Aparecen dos entradas
not found: libgsl.so.28 y libgslcblas.so.0. El resto de la salida aportada
muestra bibliotecas resueltas. Pendiente buscar paquetes con apt-cache
search libgsl, instalar los apropiados y repetir ldd antes de la prueba gráfica.

### Búsqueda de bibliotecas GSL
El alumno ejecuta apt-cache search libgsl en el clon. La salida incluye
libgsl28 (library package) y libgslcblas0 (blas library package), además
de paquetes de desarrollo, depuración y OCaml. Pendiente instalar
libgsl28 y libgslcblas0 y repetir ldd /usr/bin/xsnow.

### Bibliotecas de xsnow resueltas
Tras indicar apt-get install libgsl28 libgslcblas0, el alumno aporta una
nueva salida de ldd /usr/bin/xsnow. libgsl.so.28 y libgslcblas.so.0 se
resuelven en /lib/x86_64-linux-gnu/ y no aparece ninguna entrada not found.
Pendiente ejecutar xsnow como pablo desde una terminal del escritorio
gráfico del clon para completar el punto 2.3.8.f.

### Prueba gráfica de xsnow
Tras abrir la ventana del clon, el alumno confirma haber realizado la
ejecución de xsnow desde el escritorio. No aporta salida ni captura.
Apartado 2.3.8 completado según su confirmación; conservar RPM y DEB.

### Apartado 2.4 - Descarga de GNU Chess
El alumno confirma haber descargado gnuchess-6.2.9.tar.gz después de
indicarle la descarga con Firefox dentro del clon desde el directorio
oficial https://ftp.gnu.org/gnu/chess/. Ruta local todavía no confirmada.
Pendiente instalar dependencias con apt-get build-dep gnuchess, extraer
las fuentes, configurar, compilar e instalar manualmente.

### Apartado 2.4 - Dependencias y extracción confirmadas
El alumno confirma apt-get build-dep gnuchess y la secuencia indicada:
```bash
ls /home/pablo/Descargas/gnuchess-6.2.9.tar.gz
cd /home/pablo/Descargas
tar -xzf gnuchess-6.2.9.tar.gz
cd gnuchess-6.2.9
```
Confirmación del alumno sin salida de terminal adjunta.
Pendiente ejecutar ./configure, make y make install, y verificar rutas
y bibliotecas del ejecutable según el guion.

### Apartado 2.4 - Instalación manual de GNU Chess
El alumno confirma haber ejecutado ./configure y make en la carpeta de
fuentes. Tras indicarle make install y which gnuchess, aporta la ruta:
```text
/usr/local/bin/gnuchess
```
Pendiente consultar las bibliotecas dinámicas con
ldd /usr/local/bin/gnuchess. Conservar el tar.gz y la carpeta de fuentes.

### Apartado 2.4 completado
Salida aportada por el alumno desde la carpeta de fuentes del clon:
which gnuchess devuelve /usr/local/bin/gnuchess.
ldd /usr/local/bin/gnuchess resuelve libreadline.so.8, libm.so.6,
libc.so.6, libtinfo.so.6 y el cargador dinámico; no aparece not found.
Quedan verificadas la ruta y las bibliotecas requeridas por el apartado 2.4.

### Apartado 2.5 - Versión de Debian
El alumno aporta lsb_release -a desde el clon:
Distributor ID: Debian; Description: Debian GNU/Linux 13 (trixie);
Release: 13; Codename: trixie. Pendiente añadir el repositorio multimedia
para trixie e instalar su keyring siguiendo el guion.

### Apartado 2.5.2 - Repositorio añadido
El alumno confirma haber editado con nano /etc/apt/sources.list en el clon
y añadido la línea indicada:
```text
deb https://www.deb-multimedia.org trixie main non-free
```
Pendiente descargar e instalar deb-multimedia-keyring_2024.9.1_all.deb
antes de actualizar los índices de APT.

### Apartado 2.5.3 - Keyring instalado
El alumno confirma haber instalado deb-multimedia-keyring_2024.9.1_all.deb
tras indicarle su descarga con wget en /home/pablo/Descargas y su instalación
mediante dpkg -i deb-multimedia-keyring_2024.9.1_all.deb.
Pendiente actualizar APT, comprobar apt-cache policy e instalar deadbeef.

### Incidencias durante la actualización de 2.5
Salida aportada: keyring 2024.9.1 instalado correctamente. apt-get update
falla por una errata en sources.list: hhttps://www.deb-multimedia.org.
apt-cache policy todavía no muestra el repositorio multimedia.
El alumno ejecutó apt-get upgrade después del fallo: actualizó libpcre2,
linux-libc-dev y sustituyó xsnow 3.8.5-2 (convertido con alien) por
xsnow 1:3.8.3-1 de Debian. linux-image-amd64 quedó retenido.
Pendiente corregir hhttps a https, repetir update y comprobar policy.
Antes de la demostración, restaurar el DEB de xsnow generado con alien
y comprobar versión, bibliotecas y ejecución. No marcar 2.5 como terminado.

### Apartado 2.5 - Repositorio multimedia verificado
El alumno aporta la salida tras corregir hhttps por https: apt-get update
termina sin errores y descarga los indices de trixie/main y trixie/non-free
de deb-multimedia.org. apt-cache policy muestra ambos componentes con
prioridad 500 y origen www.deb-multimedia.org.
Pendiente actualizar paquetes con los nuevos indices, instalar deadbeef
y restaurar el DEB de xsnow convertido con Alien antes de la demostracion.

### Apartado 2.5 - Actualizacion e instalacion de DeaDBeeF confirmadas
El alumno confirma haber ejecutado apt-get upgrade y apt-get install deadbeef.
Confirmacion verbal; pendiente comprobar el ejecutable para la demostracion.
Siguiente paso: localizar en /home/pablo el DEB de xsnow convertido con Alien
para reinstalarlo, pues la actualizacion lo sustituyo por el paquete de Debian.

### xsnow convertido restaurado: version y bibliotecas verificadas
El alumno localiza /home/pablo/xsnow_3.8.5-2_amd64.deb. Tras indicar su
reinstalacion con dpkg -i, aporta xsnow -v: version 3.8.5, y
ldd /usr/bin/xsnow: todas las bibliotecas resueltas, sin not found.
Pendiente volver a comprobar la ejecucion grafica y los restantes comandos
de demostracion del apartado 2.5.7.

### Demostracion 2.5.7 - Dominio y XDM verificados
Salida aportada desde cliente1: dnsdomainname devuelve pablo.pardo.cotos.
systemctl status xdm muestra active (running), unidad static y sesion
abierta para pablo. Esto verifica su estado actual, no el comportamiento
en el siguiente arranque. Pendiente comprobar las rutas con whereis y
la conservacion de los archivos de trabajo.

### Demostracion 2.5.7 - Rutas verificadas
El alumno aporta whereis para los cinco programas:
- firefox: /usr/bin/firefox
- ncftp: /usr/bin/ncftp
- gnuchess: /usr/local/bin/gnuchess
- xsnow: /usr/bin/xsnow
- deadbeef: /usr/bin/deadbeef
Pendiente mostrar con ls los archivos de trabajo conservados y volver a
comprobar la ejecucion grafica de xsnow tras su reinstalacion.

### Demostracion 2.5.7 - Archivos de trabajo conservados
El alumno aporta los listados:
- /root: ncftp-3.2.7, fuentes .dsc y .tar.xz, DEB principal y dbgsym,
  .buildinfo y .changes; tambien el DEB de why3.
- /home/pablo: 1765827_xsnow-3.8.5-1.fc43.x86_64.rpm y
  xsnow_3.8.5-2_amd64.deb.
- /home/pablo/Descargas: gnuchess-6.2.9, gnuchess-6.2.9.tar.gz y
  deb-multimedia-keyring_2024.9.1_all.deb.
Queda verificada la conservacion de los archivos exigidos. Pendiente
recomprobar xsnow en la sesion grafica tras restaurar el paquete convertido.

### Comprobacion grafica final de xsnow
La ejecucion desde la terminal root sin pantalla disponible dio cannot open
display. Se abrio la ventana del clon cliente1-p2 mediante VBoxManage
startvm cliente1-p2 --type separate (el clon ya estaba encendido).
El alumno confirma que xsnow funciona al ejecutarlo en la sesion grafica
de Pablo. Queda verificada la ejecucion grafica tras restaurar el DEB
convertido, ademas de la version 3.8.5 y las bibliotecas ya comprobadas.
