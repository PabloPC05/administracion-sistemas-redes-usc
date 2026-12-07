# P7 — notas de ejecución (Pablo Pardo Cotos)

Guion: `docs/originales/1765854_practica7.pdf` / `docs/extraidos/p7.txt`.
Vídeo de ejemplo: `docs/originales/1765855_entrega7.5-red.mp4`.
Entrega: demo en vivo sobre las 4 MVs (`pasarela`, `servidor`, `cliente1`, `cliente2`).

## Topología, MACs e interfaces reales en UTM

Renombrado el servidor previo de P1/P5 a `servidor antiguo` (`FFC65F42-54D7-4A63-8929-2C981F1FD77A`).
Clonada `cliente1` ×3 (`pasarela`, `servidor`, `cliente2`), 1024 MiB RAM cada una.
Redes internas `lan10` y `lan20` montadas en UTM/QEMU 10.0.12 con UDP unicast en `127.0.0.1` (`-netdev dgram`) y hub L2 en `servidor` (`-netdev hubport,hubid=20`) para evitar el enrutado multicast de macOS y funcionar incluso sin conexión; slots PCI fijados (`addr=0x7`/`0x8`/`0x9`) para que los nombres de interfaz no cambien.

| MV | Interfaz | Red | MAC | IP | Notas |
|---|---|---|---|---|---|
| `pasarela` | `enp0s1` | Emulated (NAT) | `00:01:01:01:01:01` | `10.0.2.15/24` (DHCP) | Port forward TCP `127.0.0.1:4444 → 22` |
| `pasarela` | `enp0s7` | `lan10` (`dgram` `12310↔12311`) | `00:02:02:02:02:02` | `192.168.10.2/24` | Ruta estática `192.168.20.0/24 gw 192.168.10.3` |
| `servidor` | `enp0s8` | `lan10` (`dgram` `12311↔12310`) | `00:03:03:03:03:03` | `192.168.10.3/24` | Gateway `192.168.10.2` |
| `servidor` | `enp0s9` | `lan20` (`hubid=20` ↔ `12321/12322`) | `00:04:04:04:04:04` | `192.168.20.3/24` | Sin gateway; sirve DHCP en `enp0s9` |
| `cliente1` | `enp0s8` | `lan20` (`dgram` `12331↔12321`) | `00:05:05:05:05:05` | `192.168.20.200/24` | DHCP con reserva fija por MAC |
| `cliente2` | `enp0s8` | `lan20` (`dgram` `12332↔12322`) | `00:06:06:06:06:06` | `192.168.20.4/24` | DHCP dinámico (rango `.4`–`.199`) |

## 7.1 Pasarela (verificado tras reinicio)

- `/etc/hostname`: `pasarela`.
- `/etc/network/interfaces`: `enp0s1` por DHCP + `enp0s7` estática `192.168.10.2`, `netmask 255.255.255.0`, `network 192.168.10.0`, `broadcast 192.168.10.255`, `up route add -net 192.168.20.0/24 gw 192.168.10.3`.
- `/etc/sysctl.d/99-custom.conf`: `net.ipv4.ip_forward = 1`.
- Paquetes instalados: `iptables`, `iptables-persistent`.
- Reglas NAT guardadas en `/etc/iptables/rules.v4`:
  - `iptables -t nat -A POSTROUTING -s 192.168.10.0/24 ! -d 192.168.10.0/24 -j MASQUERADE`
  - `iptables -t nat -A POSTROUTING -s 192.168.20.0/24 ! -d 192.168.10.0/24 -j MASQUERADE`
- Verificado: `ifconfig -a`, `route -n`, `/proc/sys/net/ipv4/ip_forward` (`1`), `iptables-save`, `dnsdomainname` (`pablo.pardo.cotos`), `/etc/resolv.conf` (`10.0.2.3`), `wget www.usc.es` OK.

## 7.2 Servidor (verificado tras reinicio)

- `/etc/hostname`: `servidor`.
- `/etc/network/interfaces`: sin `allow-hotplug` ni `dhcp`; `auto enp0s8` estática `192.168.10.3` con `gateway 192.168.10.2`; `auto enp0s9` estática `192.168.20.3` sin gateway.
- `/etc/sysctl.d/99-custom.conf`: `net.ipv4.ip_forward = 1`.
- `/etc/resolv.conf`: `nameserver 10.0.2.3`.
- Verificado: `ping 192.168.10.2`, `ping 10.0.2.15` (0 % pérdida), `wget www.usc.es` OK.

## 7.3 Clientes (configuración temporal guardada)

- Guardado script ejecutable `/root/red_temporal.sh` en `cliente1` (`192.168.20.200`) y `cliente2` (`192.168.20.4`) con `ifconfig enp0s8 ...`, `route add default gw 192.168.20.3`, `/etc/resolv.conf` y `echo 1 > /proc/sys/net/ipv4/ip_forward`.

## 7.4 Servidor y clientes DHCP (verificado)

- En `servidor`: instalado `isc-dhcp-server`.
  - `/etc/default/isc-dhcp-server`: `INTERFACESv4="enp0s9"`, `#INTERFACESv6=""`.
  - `/etc/dhcp/dhcpd.conf`: `option domain-name "pablo.pardo.cotos"`, `option domain-name-servers 10.0.2.3, 8.8.8.8, 8.8.4.4, 193.144.75.9, 193.144.75.12`, `subnet 192.168.20.0 netmask 255.255.255.0` (`range 192.168.20.4 192.168.20.199`, `broadcast 192.168.20.255`, `routers 192.168.20.3`), `host cliente1` (`hardware ethernet 00:05:05:05:05:05`, `fixed-address 192.168.20.200`).
  - Validado con `dhcpd -t -cf /etc/dhcp/dhcpd.conf` y servicio `isc-dhcp-server` activo al arranque.
- En `cliente1` y `cliente2`: instalado `isc-dhcp-client` (`/usr/sbin/dhclient`), `/etc/network/interfaces` con `allow-hotplug enp0s8` / `iface enp0s8 inet dhcp`.
- Verificado: `cliente1` recibe `192.168.20.200`, `cliente2` recibe `192.168.20.4`, ambos con DNS/dominio por DHCP y acceso a Internet (`wget www.usc.es`). Probado `ifconfig enp0s8 0` → `dhclient enp0s8` → recupera `.200` y `wget` OK.

## 7.5 Nombres (`/etc/hosts`) y guion de demo en clase (`entrega7.5`)

- `/etc/hosts` en las 4 MVs incluye `127.0.1.1 <propio>.pablo.pardo.cotos <propio>` y las tres entradas estáticas (`192.168.10.2 pasarela`, `192.168.10.3 servidor`, `192.168.20.200 cliente1` con FQDN `*.pablo.pardo.cotos`).
- **Orden de arranque en clase:** primero `pasarela` y `servidor` (esperar a que `servidor` termine de arrancar) y luego `cliente1` y `cliente2`.

### Comandos para la demo en vivo

1. **Desde el Mac a `pasarela`:**
   ```bash
   ssh -p 4444 pablo@localhost
   su -
   ifconfig -a | less
   route -n
   cat /proc/sys/net/ipv4/ip_forward
   iptables-save
   dnsdomainname
   cat /etc/resolv.conf
   wget www.usc.es
   exit
   ```
2. **Desde `pasarela` a `servidor`:**
   ```bash
   ssh servidor
   su -
   ifconfig -a | less
   route -n
   cat /proc/sys/net/ipv4/ip_forward
   dnsdomainname
   cat /etc/resolv.conf
   wget www.usc.es
   exit
   ```
3. **Desde `servidor` a `cliente1`:**
   ```bash
   ssh cliente1.pablo.pardo.cotos
   su -
   ifconfig
   route -n
   cat /etc/resolv.conf
   dnsdomainname
   wget www.usc.es
   exit
   ```
4. **Desde `cliente1` (o `servidor`) a `cliente2`:**
   ```bash
   ssh 192.168.20.4
   su -
   ifconfig
   route -n
   dnsdomainname
   cat /etc/resolv.conf
   wget www.usc.es
   exit
   ```
5. **Prueba de DHCP en la consola gráfica de `cliente1` en UTM** (ojo: la interfaz es `enp0s8`):
   ```bash
   su -
   ifconfig enp0s8 0
   ifconfig enp0s8
   dhclient enp0s8
   ifconfig enp0s8
   wget www.usc.es
   ```

## Estado
- [x] Backup `pre-p7` en `cliente1` + renombrado `servidor` → `servidor antiguo`
- [x] Clones (`pasarela`, `servidor`, `cliente2`) + red virtual UTM (`dgram`/`hubport`, port forward `4444→22`, MACs `00:01`–`00:06`)
- [x] 7.1 `pasarela` configurada y verificada tras reinicio
- [x] 7.2 `servidor` configurado y verificado tras reinicio
- [x] 7.3 scripts temporales `/root/red_temporal.sh` guardados en `cliente1` y `cliente2`
- [x] 7.4 `isc-dhcp-server` + `isc-dhcp-client` configurados y probados (`ifconfig enp0s8 0` + `dhclient enp0s8`)
- [x] 7.5 `/etc/hosts` en las 4 MVs y verificación completa estilo `entrega7.5`
- [x] Snapshots `p7-final` en las 4 MVs
