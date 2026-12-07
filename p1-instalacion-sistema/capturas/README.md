# P1 — Instalación del Sistema (T1, límite 25-sep 14:00, 10 ptos)

Guion: `docs/originales/1765813_practica1.pdf` (Debian 13 Trixie netinst amd64).
Vídeos: `p1.1_cliente`, `p1.2_servidor`, `p1.9_backups` + ejemplos `entrega1.*`.

- **1.1 Cliente (2p):** MV `cliente1`, 2 GB RAM, EFI, disco 50 GB, particionado guiado con `/home` separada, sin escritorio, GRUB en /dev/sda. Dominio y usuario con datos propios. Entrega: `dnsdomainname` + `df -h`.
- **1.2 Servidor (6p):** MV `servidor`, 2 GB RAM, discos 100+50 GB, LVM (homevol/swapvol/rootvol/usrvol/varvol/tmpvol) + LUKS con 3 claves distintas. Entrega: arranque pidiendo 3 claves + `dnsdomainname, vgs, lvs, ls /dev/mapper, free -h, df -hT`.
- **1.3 GRUB (2p):** superusuario propio en `40_custom`, clave con `grub-mkpasswd-pbkdf2`, Debian sin clave / avanzadas+edición con clave. Entrega: arranque probando casos + `dnsdomainname`.
- Backup OBLIGATORIO antes (Export to OCI o snapshot). Ver resolución de problemas en el guion (pantalla negra, sin red, GRUB roto, Hyper-V vs Docker).
