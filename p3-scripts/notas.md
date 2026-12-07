# P3 — notas (scripts TERMINADOS y validados con diff vacío)

Guion: `docs/originales/1765831_practica3.pdf` / `docs/extraidos/p3.txt`.
Datos: `docs/originales/1765832_pruebas.tar.gz` (dirs reales `ej1..ej4`;
el guion y los vídeos dicen "ej5" para contraseñas — errata, es `ej4`).
Límite T3: 25-oct 23:59. Entrega: `.tar.gz` plano por USC virtual + vídeos.
⚠️ Antipagio automático = suspenso. Estos scripts son originales.

## Validación hecha aquí (2026-09-09, diff vacío en los 4)
- ej1: `ls *.epub | ./ej1.sh | bash` en ebooks/ → 11 ficheros idénticos a `renombrados.tar.gz`.
- ej2: `./ej2.sh disco1.txt disco2.txt malas.txt` → idéntico a `listado_resultado.txt`
  (3169 líneas, con `LC_ALL=en_US.utf8`; en la MV con `es_ES.UTF-8` da igual
  resultado — el orden con `-` usa colación UTF-8, no byte).
- ej3: `./ej3.py fichero.txt` → idéntico a `ej3/resultado.txt`.
- ej4: `-c 1000 -f contrasenas.txt` → idéntico a `contrasenas_chequeadas.txt`;
  `-g 1000 -f gen.txt` + rechequeo → 1000/1000 SI; `-g`+`-c` error argparse;
  sin args genera una; ejemplo del guion (`Pataca/Pataca2012/P&ate201`) → NO/NO/SI.

## Pendiente (en cualquier Linux, grabar con VirtualBox recording)
1. Revalidar en la MV/cliente o PC con locale es_ES: repetir los 4 diff.
2. Crear el tarball plano (parte de la práctica): `tar -czf p3.tar.gz ej1.sh ej2.sh ej3.py ej4.py`
   (sin subdirectorios; NO rar/zip/7z).
3. Grabar 4 vídeos estilo `entrega3.*`: 3.1 renombrado+comparar con renombrados;
   3.2 ejecutar con 3 ficheros, redirigir y `diff` vacío; 3.3 guardar salida y `diff`;
   3.4 sin args, `-g3`, `-c3` interactivo, incompatibilidad `-g -c`, `-c1000 -f`,
   generar 1000 y rechequear (todo SI).

## Estado
- [x] ej1.sh, ej2.sh, ej3.py, ej4.py en este dir + validados
- [ ] Revalidación en MV + tarball + 4 vídeos
