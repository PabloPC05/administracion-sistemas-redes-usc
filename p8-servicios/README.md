# P8 — Gestión de servicios (T8, límite 3-4 dic según grupo, 10 ptos)

Guion: `docs/originales/1765857_practica8.pdf`. Sobre red P7 (pasarela+servidor+cliente1). SSH vía pasarela:4444.

- **8.1 NFSv4 (4p):** `nfs-kernel-server` en servidor, bind `/home`→`/srv/nfs4/home` (fstab), `/etc/exports` (+raíz NFSv4, rw, **`no_root_squash`** para LDAP), `showmount`; en cliente `nfs-common`, montar en **`/home`** (comentar /home local en fstab), comprobar UID y fichero cruzado. Entrega: homes + fichero cruzado + `dnsdomainname`.
- **8.2 Samba (1p):** `samba/smbclient`, `[publico]` → `/tmp` (public yes, read-only), `smbpasswd -a`, `smbclient -L` + accesos `-U`. Entrega: accesos en vivo.
- **8.3 LDAP (5p):** `slapd/ldap-utils`, `slapcat` (`dc=nombre,apellido1,apellido2`), ajustar e insertar `base/group/people.ldif` (`ldapadd`, usuarios en `files_ldap.tgz`), `ldapsearch`; cliente: `ldap.conf` (BASE+URI), `libnss-ldapd/libpam-ldap` (autocreación homes), `nsswitch.conf` (+ldap ×4), `pam-auth-update [--force]`, reboot → login `pepe` por SSH con home en NFS. Entrega: `ldapsearch|less` en servidor + SSH/home en cliente.
