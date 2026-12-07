# P2 — Instalación de software (T2, límite 2-oct 14:00, 10 ptos)

Guion: `docs/originales/1765823_practica2.pdf`. SSH: cliente→2222, servidor→3333.

- **2.1 dpkg servidor (2p):** búsquedas por patrón, `dpkg -S /usr/bin/yes`, `dpkg-reconfigure tzdata`, instalar `why3` a mano (dependencias rotas → `--list/-s/-L`, purga). Entrega: fichero txt con comandos usados.
- **2.2 APT servidor (2p):** update/upgrade, `apt-cache` (ssh-server), instalar ssh+vim+net-tools+nedit, transferencia PC→servidor + ssh. Entrega: mostrar fichero, transferencia y `vgs`.
- **2.3 APT cliente (3p):** contrib+non-free, Firefox Debian, X11+xfce4+xdm (`systemctl`), `ncftp` desde fuentes, `xsnow*.fc43.rpm` → `alien` → .deb → `ldd`. Entrega 2.5 conjunta.
- **2.4 Compilación (2p):** `gnuchess-6.2.9.tar.gz` a mano + `which/whereis/ldd`.
- **2.5 Repos (1p):** deb-multimedia trixie + keyring + `deadbeef`. Entrega: `dnsdomainname, systemctl status lightdm|xdm, whereis×6, xsnow -v, ldd xsnow, apt-cache policy, ls` del dir de trabajo.
