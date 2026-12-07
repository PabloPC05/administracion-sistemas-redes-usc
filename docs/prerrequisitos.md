# Prerrequisitos ASR — verificados contra los guiones `practicaN.pdf`

## Base común

- PC con virtualización (VT-x/AMD-V), 16 GB RAM recomendado, ~20 GB libres + backups aparte.
- **VirtualBox** (las prácticas lo asumen: snapshots, Export to OCI, port forwarding, Internal Network).
- ISO **Debian 13.6.0 Trixie amd64 netinst** (`debian-13.6.0-amd64-netinst.iso`). Otras distros valen pero cambia la configuración (p. ej. red en Ubuntu ≠ Debian).
- Datos personales en TODO: dominio `nombre.apellido1.apellido2`, usuario `nombre`, VG LVM `nombre apellido1 apellido2` — se usan para comprobar autoría individual. **Prohibido copiar/compartir MVs.**
- Backups: exportar MVs (Export to OCI) o snapshot **antes** de cada práctica y tras cada avance.
- Si se trabaja en la red cableada USC: proxy `http://proxy2.usc.es:8080/` (instalador + `/etc/apt/apt.conf`). En portátil/fuera, sin proxy.
- Incompatibilidad conocida: Docker activa Hyper-V y rompe VirtualBox → desactivar Hyper-V (`bcdedit /set hypervisorlaunchtype off`).

## Por práctica

- **P1 Instalación (Debian):** cliente 2 GB RAM/50 GB EFI + particionado guiado con `/home` separada, sin escritorio (solo utilidades estándar), GRUB en /dev/sda. Servidor 2 GB RAM, discos 100+50 GB, LVM (homevol 30G btrfs, swapvol 2G clave aleatoria, rootvol 20G ext4, usrvol 40G ext4, varvol 40G XFS, tmpvol resto ext3) + LUKS con 3 contraseñas distintas. GRUB con superusuario + `grub-mkpasswd-pbkdf2` en cliente.
- **P2 Software (dpkg/APT):** SSH con port forwarding (cliente 2222, servidor 3333), `openssh-server`, `vim`, `net-tools`, `nedit`. X11 + xfce4 + xdm, Firefox Debian, `ncftp` desde fuentes (`apt-get source --compile` + `build-dep`), `alien` para convertir `xsnow-3.8.5-1.fc43.x86_64.rpm` a .deb, `gnuchess-6.2.9` compilado a mano, repo deb-multimedia (trixie, non-free) para `deadbeef`. Conservar los .deb/tar.gz generados + fichero con comandos dpkg.
- **P3 Scripts:** Bash + `sed/awk/cat`, Python 3 (`#!/usr/bin/env python3`, `argparse`). Entrega `ej1.sh,ej2.sh,ej3.py,ej4.py` en **un .tar.gz sin subdirectorios** (+ vídeos con VirtualBox recording). `pruebas.tar.gz` + `ebooks.tar.gz` para validar con `diff`.
- **P4 Procesos:** `test1/test2/test3` de `programas.tgz` (+ARM), `top` (núcleos/hilos), `kill/killall`, `ulimit`, `strace -c`, `/proc/PID/fd`, `at` + `cron` (`/var/log/trabajan.log`), `dump/restore` (niveles 0 y 5). Entrega: txt con 4.1–4.3 + demos 4.4/4.5 en clase.
- **P5 Ficheros:** `find` sobre `pruebas.tgz` (entrega txt con comandos). Servidor: 3er disco 75 GB → `pvcreate/vgextend`, `swapvol2` 2 GB + LUKS random + `crypttab/fstab`, extender tmp +20 GB (`fsadm`), var +30 GB y home con resto (XFS/btrfs en caliente), keyfiles en `/etc/keys` (solo root) para pedir solo la clave de `/` al arrancar.
- **P6 Usuarios:** OTPW por SSH, quotas (`100kB soft/125kB hard`, 10/15 ficheros en /home), `grupos.sh` (7 dptos + jefes/empleados, `/home/{dpto}`, `work`, `/home/comun` + `comunJefes`, ver `arbol_grupos.txt`), `usuarios.py` (argparse `-u -d -j/-e -p -f`, `pwd/grp/subprocess`, `passlib md5_crypt`, validez 30/10 días, symlinks). Entrega: `tar.gz` con ambos scripts + demo.
- **P7 Redes:** 4 MVs clonadas de cliente1 (MACs 00:01..06), LAN10 `192.168.10.0/24` + LAN20 `192.168.20.0/24`, pasarela con NAT (`iptables MASQUERADE` + `iptables-persistent`), `ifconfig/route` fijos + temporales, `isc-dhcp-server` (rango .4–.199, fija .200 para cliente1 por MAC), SSH PC→pasarela puerto 4444. Entrega demo en vivo.
- **P8 Servicios:** NFSv4 (`/srv/nfs4/home`, `no_root_squash`, fstab en cliente comentando /home local), Samba (`[publico]` /tmp solo lectura + `smbpasswd`), OpenLDAP (`slapd/ldap-utils`, `base/group/people.ldif` con `dc=nombre,apellido1,apellido2`, cliente con `libnss-ldapd/libpam-ldap` + autocreación de homes sobre NFS).

## Grabación de entregas

Vídeos con VirtualBox (menú recording, quedan en el directorio de la MV) u OBS, sin datos ajenos en pantalla. Varias entregas son **en clase y en directo**.
