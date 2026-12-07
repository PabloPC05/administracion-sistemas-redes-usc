# P5 — Gestión de ficheros (T5, límite 11-nov 19:30, 10 ptos)

Guion: `docs/originales/1765844_practica5.pdf`. Todo LVM en **servidor** (último uso de esta MV).

- **5.1 find (2p, cualquier Linux):** `pruebas.tgz` con `zxpvf` (preserva permisos), 5 búsquedas (permisos exactos/mínimos, `-iname`+tamaño+`-o -type d -name`, `-not -path …/mal/*`, `-mtime +365 -exec cp`). Entrega: txt con los comandos.
- **5.2 3er disco + swap (2p):** disco 75 GB SATA → `fdisk` → `pvcreate/vgextend`, `swapvol2` 2 GB + LUKS random (`cryptsetup`, `/dev/urandom`) + `mkswap/swapon` + `crypttab/fstab`, reboot con 2 swaps.
- **5.3 /tmp +20 GB y cifrado (2p):** `lvextend` + `fsadm` en caliente, comentar fstab, `cryptsetup luksFormat` (¡borra!), ext3 de nuevo, UUID, crypttab+fstab (extensión `crypt`), `chmod 1777`, reboot con +1 clave.
- **5.4 /var +30 GB y /home resto (2p):** extender LV + LUKS + fs en caliente (`fsadm` en XFS, `btrfs filesystem resize max /home`), reboot y `df`.
- **5.5 keyfiles (2p):** `/etc/keys` (root 700/400) para home/var/tmp → arranque pide **solo** la clave de `/`. Entrega: arranque 1 clave + `pvs,vgs,lvs,ls /dev/mapper,free,df -h`.
