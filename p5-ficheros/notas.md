# P5 — notas (5.1 VALIDADO aquí; 5.2–5.5 en servidor, su último uso)

Guion: `docs/originales/1765844_practica5.pdf` / `docs/extraidos/p5.txt`.
Datos: `docs/originales/1765845_pruebas.tgz`.
Límite T5: 11-nov 19:30. Entrega: txt con comandos find + demo LVM en clase.

## 5.1 find — COMANDOS VALIDADOS aquí (2026-09-09, salidas = guion)
Descomprimir con `tar -zxpvf pruebas.tgz` (preserva permisos) y, SIN entrar
en `pruebas`, desde el dir que lo contiene:
1. `find pruebas -perm 567` → `pruebas/permisos/fich567.txt`
2. `find pruebas -perm -067` → los 16 `fich{0,1,2,3,4,5,6,7}{6,7}7.txt`
3. `find pruebas \( -type f -iname '*.txt' -size +9c \) -o \( -type d -name '*.bak' \)` → `fich.TXT`, `dir.bak`
4. `find pruebas -path '*mal*' -prune -o -type f -name '*.tex' -print` → `2.tex`, `3.tex`
5. `find pruebas -type f -mtime +365 -exec cp {} pruebas/antiguos \;` → copia `hace_un_ano.txt`
   (en disco con guiones bajos; el guion lo escribe con espacios).
El txt a entregar es esta lista de comandos.

## 5.2 tercer disco + swapvol2 (en servidor)
VirtualBox: disco 75 GB en SATA → `fdisk /dev/sdc` (una partición sdc1) →
`pvcreate /dev/sdc1` + `vgextend pablo_pardo_cotos /dev/sdc1` →
`lvcreate -L 2G -n swapvol2 pablo_pardo_cotos` →
`cryptsetup -c plain -s 256 -h plain -d /dev/urandom create pablo_pardo_cotos-swapvol2_crypt /dev/mapper/pablo_pardo_cotos-swapvol2`
(no LUKS, clave aleatoria) → `mkswap /dev/mapper/…-swapvol2_crypt` +
`swapon` → añadir líneas a `/etc/crypttab` y `/etc/fstab` (mismo formato que
la swap existente) → reboot: 2 swaps activas (`free`).

## 5.3 /tmp +20 GB y cifrado
`lvextend -L +20G …/tmpvol` + `fsadm resize …/tmpvol` en caliente (`df`);
comentar /tmp en fstab + reboot (o matar procesos en uso);
`cryptsetup luksFormat …/tmpvol` (¡BORRA todo! no usar dd: la MV crecería) →
`luksOpen … tmpvol_crypt` → `mkfs.ext3` → UUID (`blkid`) → línea en crypttab
(formato como las demás) → reboot (pide +1 clave) → descomentar fstab
apuntando al `_crypt`, `mount /tmp`, `chmod 1777 /tmp` (sticky).

## 5.4 /var +30 GB, /home resto (en caliente)
var: `lvextend -L +30G` → `cryptsetup resize …-varvol_crypt` (sin tamaño) →
`fsadm resize` (XFS) → `df`. home: `lvextend -l +100%FREE …/homevol` →
`cryptsetup resize …-homevol_crypt` →
`btrfs filesystem resize max /home` (literal) → `df`. Reboot y comprobar.

## 5.5 keyfiles → arranque con 1 sola clave (demo `entrega5.5`)
`mkdir /etc/keys` (700 root), 3 ficheros (400 root, p. ej. `dd … /dev/urandom`);
`cryptsetup luksAddKey` en home/var/tmp (pide la clave antigua; NO borrarla);
`cryptsetup luksDump` (slots); crypttab con los ficheros de claves → reboot:
solo pide la de `/`. Demo: arranque 1 clave + `pvs,vgs,lvs,ls /dev/mapper,free,df -h`
(esperado: 3 PV 100+50+75, 7 LV con swapvol2, 6 `_crypt`, tmp 46G, home 51G, var 68G).

## Estado
- [x] 5.1 validado + runbook 5.2–5.5
- [ ] txt find + 5.2–5.5 en servidor + snapshot (último uso del servidor)
