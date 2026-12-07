# Objetivo de este repositorio

> Plan escrito el 2026-09-07, cuando el repo era privado. Se conserva como se escribió; desde el 2026-12-07 el repo es público y el resumen al día está en `README.md`.

Realizar las **8 prácticas de Administración de Sistemas e Redes [G4012322]
(USC 2026/2027)** tal como las pide el profesor, de forma individual,
trazable y verificable — y dejar todo preparado para que un agente futuro
pueda continuar el trabajo práctica por práctica.

## Meta

Para cada práctica P1–P8, producir su entrega exacta según el guion
(`docs/originales/17658XX_practicaN.pdf`, no versionado) y los vídeos de
ejemplo (`docs/originales/*.mp4`, no versionados):

| Práctica | Entrega esperada |
|----------|------------------|
| P1 Instalación | Demo en clase: cliente (`dnsdomainname, df -h`), servidor (arranque con 3 claves + `vgs/lvs/mapper/free/df -hT`), GRUB (casos con/sin clave) |
| P2 Software | Fichero txt con comandos dpkg + demos ssh/vgs + batería `whereis/xsnow/apt-cache policy/ls` |
| P3 Scripts | `ej1.sh,ej2.sh,ej3.py,ej4.py` en .tar.gz plano + vídeos estilo ejemplos |
| P4 Procesos | txt con 4.1–4.3 + demos `at`/cron (`trabajan.log`) y dump/restore |
| P5 Ficheros | txt con comandos `find` + demo LVM (arranque con 1 clave, `pvs/vgs/lvs/mapper/free/df -h`) |
| P6 Usuarios | `tar.gz` con `grupos.sh`+`usuarios.py` + demo (`ls -Rl /home`, `lista.txt`, login y permisos) |
| P7 Redes | Demo en vivo de las 4 MVs (ssh -p 4444, iptables, DHCP, nombres) |
| P8 Servicios | Demo NFS (fichero cruzado) + Samba + LDAP (`ldapsearch`, login pepe con home NFS) |

Detalle por práctica en `pN-*/README.md`. Fechas límite en `README.md`.

## Reglas innegociables

1. **Trabajo individual.** Datos propios en todo (dominio, usuario, VG LVM).
   Prohibido copiar/compartir MVs, scripts o entregas. P3 tiene detección
   automática de plagio (este curso + anteriores) = suspenso + parte a la universidad.
2. **Repo siempre privado.** Los guiones y vídeos del Campus están versionados
   aquí para trabajar (repo privado); las transcripciones completas, ISOs,
   discos de MV y grabaciones propias de entrega NO se versionan
   (ver `.gitignore`).
3. **El agente nunca entrega nada al Campus.** No envía tareas, no publica en
   foros, no responde cuestionarios. Las entregas las hace el alumno.
4. **Nada de credenciales** en el repo (claves LUKS, contraseñas de prueba).
5. Verificar siempre contra el guion PDF y el vídeo de ejemplo antes de dar
   algo por terminado; el contenido del Campus manda.

## Cómo debe trabajar un agente futuro (playbook)

Por cada práctica, en orden P1→P8 (P7 exige clonar cliente1; P8 exige la red de P7):

1. **Leer** `docs/extraidos/pN.txt` (texto del guion) y el `pN-*/README.md`.
2. **Transcribir** los vídeos de esa práctica si hace falta detalle visual:
   `uv run --with faster-whisper --no-project python scripts/transcribir_videos.py
   --filter <pN|entregaN|tema> --model small` (medium si tiny/small no bastan).
   Salida en `docs/transcripciones/` (no versionado).
3. **Implementar** en la MV correspondiente (cliente/servidor) o en `pN-*/`
   (scripts P3/P6): escribir configs y scripts propios, probarlos, comparar con
   las salidas esperadas del guion (`diff` donde aplique).
4. **Verificar** con la checklist de entrega del guion + comandos exactos del
   vídeo de ejemplo. Anotar en `pN-*/notas.md` lo ejecutado y su salida.
5. **Preparar la demo**: lista de comandos a teclear en clase + backup/snapshot
   previo (toda P1–P8 asume MVs con snapshot al día).

## Estado actual (2026-09-07)

- [x] Índice del Campus, descarga completa 43/43 con SHA-256 (`manifest.json`)
- [x] Guiones extraídos a texto (`docs/extraidos/pN.txt`)
- [x] Pipeline de transcripción validado (muestra 30 s OK con tiny)
- [x] Estructura P1–P8 + prerrequisitos verificados contra guiones
- [ ] P1: ISO Debian 13.6.0 + MVs cliente1/servidor (+backups)
- [ ] Transcripciones completas por práctica (bajo demanda del agente)
- [ ] P2–P8: implementación en MVs y demos de entrega

## Mapa del repo

- `p1-…/ … p8-…/`: un README operativo por práctica + futuro `notas.md` y scripts.
- `docs/`: `prerrequisitos.md`, `transcripcion.md`, `inventario.md`, este objetivo,
  más `originales/` (43 recursos del Campus versionados) y `extraidos/`
  (texto de los 8 guiones). `transcripciones/` es local (ignorado).
- `scripts/`: `descargar_originales.py` (re-descarga con el MCP mcp-usc),
  `transcribir_videos.py` + `requirements-transcribe.txt`.
- `assets/`: capturas propias si hacen falta.
