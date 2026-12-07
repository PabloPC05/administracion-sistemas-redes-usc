# P8 — notas de ejecución (Pablo Pardo Cotos)

Guion: `docs/originales/1765857_practica8.pdf` / `docs/extraidos/p8.txt`.
Apuntes de referencia: `Apuntes_de_Administracion_De_Sistemas_Y_Redes.pdf` (§4.2 NFS, §4.3 Samba, §4.4 LDAP, pp. 227–242).
Vídeos de ejemplo: `entrega8.1-nfs.mp4`, `entrega8.2-samba.mp4`, `entrega8.4-ldap.mp4`, `p8.3_ldap.mp4`.
Entrega: demo en vivo en clase sobre la red de P7 (`pasarela` + `servidor` + `cliente1`); no se sube nada al Campus Virtual.

> **Orden de arranque en clase:** primero `pasarela` y `servidor` (esperar a que `servidor` termine de arrancar) y luego `cliente1`.

## 8.1 Servicio de NFSv4 (verificado tras reinicio)

- **En `servidor`:**
  - Instalados `nfs-kernel-server` y `nfs-common`.
  - Creado `/srv/nfs4/home` y montado con `mount --bind /home /srv/nfs4/home/`.
  - Añadido a `/etc/fstab` (manteniendo intacta la línea original de `/home`):
    ```
    /home	/srv/nfs4/home/	none	bind	0	0
    ```
  - Añadido a `/etc/exports` (para LAN20 `192.168.20.0/24`, con `no_root_squash` para que LDAP cree homes):
    ```
    /srv/nfs4 192.168.20.0/24(rw,sync,fsid=0,crossmnt,no_subtree_check,no_root_squash)
    /srv/nfs4/home 192.168.20.0/24(rw,sync,no_subtree_check,no_root_squash)
    ```
  - Aplicado con `exportfs -ra` y `systemctl restart nfs-kernel-server`.
  - Verificado con `showmount --exports localhost`: exporta `/srv/nfs4/home` y `/srv/nfs4` a `192.168.20.0/24`.
- **En `cliente1`:**
  - Instalado `nfs-common`.
  - Montado `servidor:/home` en `/home` (`mount -t nfs4 servidor:/home /home`).
  - En `/etc/fstab`: comentada la línea antigua de `/home` (`UUID=2cc0e756-...`) y añadida:
    ```
    servidor:/home	/home	nfs4	rw,auto,_netdev	0	0
    ```
  - Reiniciado `cliente1` y verificado: `mount -t nfs4` muestra `servidor:/home on /home type nfs4 (rw,...,_netdev)`, `dnsdomainname` devuelve `pablo.pardo.cotos` y `touch ~/prueba.txt` en `cliente1` aparece inmediatamente en `/home/pablo/prueba.txt` de `servidor` (limpiado tras la prueba).

## 8.2 Servicio de Samba (verificado)

- **Paquetes:** `samba`, `samba-common` y `smbclient` en `servidor`; `smbclient` en `cliente1` *(en Debian 13 el cliente es el paquete `smbclient`, equivalente al `samba-client` citado en el guion)*.
- **En `servidor`:**
  - Añadida la sección `[publico]` en `/etc/samba/smb.conf`:
    ```ini
    [publico]
       comment = Cosas publicas
       path = /tmp
       public = yes
       writable = no
    ```
  - Validado con `testparm -s`, reiniciado `smbd` (`systemctl restart smbd`) y añadida clave Samba para `pablo` con `smbpasswd -a pablo`.
- **Verificado desde `cliente1`:**
  - `smbclient -L //servidor` lista `publico` (`Cosas publicas`) y `pablo` (`Home Directories`).
  - `smbclient -U pablo //servidor/pablo` muestra el contenido de `/home/pablo`.
  - `smbclient -U pablo //servidor/publico` muestra el contenido de `/tmp`.

## 8.3 Servicio de LDAP (verificado tras reinicio)

- **Servidor LDAP (`servidor`):**
  - Copiados `base.ldif`, `group.ldif` y `people.ldif` (adaptados a `dc=pablo,dc=pardo,dc=cotos`, con saltos LF) a `/home/pablo/`.
  - Instalados `slapd` y `ldap-utils` (DN base `dc=pablo,dc=pardo,dc=cotos`, administrador `cn=admin,dc=pablo,dc=pardo,dc=cotos`, verificado con `slapcat`).
  - Cargados con `ldapadd -x -D cn=admin,dc=pablo,dc=pardo,dc=cotos -W -f <fichero>.ldif` (`ou=groups`, `ou=people`, `cn=empleados`, y los 11 usuarios `pepe`, `josue`, `moises`, `abraham`, `abel`, `cain`, `jacob`, `mateo`, `isaias`, `isac`, `jeremias`).
  - Verificado con `ldapsearch -x -b dc=pablo,dc=pardo,dc=cotos` → `numResponses: 16`, `numEntries: 15`, `result: 0 Success`.
- **Cliente LDAP (`cliente1`):**
  - Instalado `ldap-utils` y configurado `/etc/ldap/ldap.conf`:
    ```
    BASE	dc=pablo,dc=pardo,dc=cotos
    URI	ldap://servidor
    ```
  - Comprobado `ldapsearch -x -b dc=pablo,dc=pardo,dc=cotos` con la misma salida que en `servidor`.
  - Instalados `libnss-ldapd` y `libpam-ldap` (Debian selecciona `libpam-ldapd`, `nslcd`, `nscd`, `nslcd-utils`, igual que en `p8.3_ldap.mp4`), configurados con URI `ldap://servidor` y base `dc=pablo,dc=pardo,dc=cotos`.
  - En `/etc/nsswitch.conf`, `ldap` añadido en las 4 líneas (`passwd`, `group`, `shadow`, `gshadow`):
    ```
    passwd:         files systemd ldap
    group:          files systemd ldap
    shadow:         files systemd ldap
    gshadow:        files systemd ldap
    ```
  - Actualizado PAM con `pam-auth-update --force` activando `Unix authentication`, `LDAP Authentication`, `Register user sessions in the systemd control group hierarchy` y `Create home directory on login` (`pam_mkhomedir.so` en `/etc/pam.d/common-session`, `pam_ldap.so` en `/etc/pam.d/common-auth`).
  - Reiniciado `cliente1` y verificado login SSH con `pepe@cliente1`: `uid=2000(pepe) gid=2000(empleados)`, creado automáticamente `/home/pepe` sobre NFS (visible en `servidor` como `2000:2000`; `id pepe` en `servidor` confirma que no existe localmente). Se borró `/home/pepe` tras la prueba para que en la demo vuelva a mostrar `Creating directory '/home/pepe'.`.

## Comandos para la demo en vivo (equivalentes a los vídeos)

### 1. Entrega 8.1 — NFS (`entrega8.1-nfs.mp4`)
```bash
# Desde el Mac:
ssh -p 4444 pablo@localhost
ssh servidor
dnsdomainname
ls prueba.txt          # No existe
ssh cliente1
dnsdomainname
touch prueba.txt
exit
ls prueba.txt          # Ahora sí existe en servidor
```

### 2. Entrega 8.2 — Samba (`entrega8.2-samba.mp4`)
```bash
# Desde el Mac → pasarela → cliente1:
ssh -p 4444 pablo@localhost
ssh cliente1
smbclient -U pablo //servidor/pablo    # dentro: ls, quit
smbclient -U pablo //servidor/publico  # dentro: ls, quit
```

### 3. Entrega 8.3 — LDAP (`entrega8.4-ldap.mp4`)
```bash
# Desde el Mac → pasarela → servidor:
ssh -p 4444 pablo@localhost
ssh servidor
su -
ldapsearch -x -b dc=pablo,dc=pardo,dc=cotos | less
exit
ssh pepe@cliente1      # (o josue@cliente1; clave = mismo nombre)
                       # Muestra: Creating directory '/home/pepe'.
ls
```

## Estado
- [x] 8.1 NFSv4 configurado y verificado tras reinicio en `servidor` y `cliente1`
- [x] 8.2 Samba configurado y verificado (`//servidor/pablo` y `//servidor/publico`)
- [x] 8.3 OpenLDAP configurado y verificado en `servidor` y `cliente1` (autocreación de home sobre NFS)
- [ ] Snapshot `p8-final` en UTM (recomendado antes de la demo en clase)
