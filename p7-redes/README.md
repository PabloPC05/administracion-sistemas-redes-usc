# P7 — Gestión de redes (T7, límite 1-3 dic según grupo, 10 ptos)

Guion: `docs/originales/1765854_practica7.pdf`. 4 MVs clonadas de cliente1 (MACs 00:01–06, linked clone si falta espacio; 1 GB RAM si hace falta).

- Red: LAN10 `192.168.10.0/24` (pasarela `192.168.10.2` / servidor `192.168.10.3`) + LAN20 `192.168.20.0/24` (servidor `192.168.20.3`, cliente1 `.200` fija, cliente2 `.4–.199` DHCP), pasarela con NAT (`/etc/network/interfaces` estático + `up route add -net 192.168.20.0/24 gw 192.168.10.3`, `net.ipv4.ip_forward` en `99-custom.conf`, `iptables MASQUERADE` ×2 redes + `iptables-persistent`). SSH PC→pasarela puerto **4444**.
- **7.1 pasarela, 7.2 servidor** (2+2p): IPs estáticas, forwarding, DNS, `wget www.usc.es`/`apt-get update`.
- **7.3 clientes temporal** (2p): `ifconfig`+`route` (guardar comandos en fichero), `echo 1 > …/ip_forward` como ejercicio.
- **7.4 DHCP** (3p): `isc-dhcp-server` en interfaz LAN20, `dhcpd.conf` (dominio propio, DNS, subnet, rango .4–.199, routers) + reserva .200 para cliente1 por MAC, `dhclient` en clientes, orden de arranque servidor→clientes.
- **7.5 nombres** (1p): `/etc/hosts` en las 4. Entrega demo: PC→pasarela (ssh -p 4444: `ifconfig -a,route -n,ip_forward,iptables-save,dnsdomainname,resolv.conf,wget`) → servidor → cliente1/cliente2 + prueba DHCP en cliente1.
