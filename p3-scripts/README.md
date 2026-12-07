# P3 — Programación de scripts (T3, límite 25-oct 23:59, 10 ptos)

Guion: `docs/originales/1765831_practica3.pdf`. Datos: `pruebas.tar.gz` (+`ebooks.tar.gz`).
⚠️ Antipagio automático (este curso + anteriores) → suspenso directo. Trabajo individual.

- **3.1 sed (2p):** `ls *.epub | ./ej1.sh | bash`, `tituloXautor.epub` → `mv … autor-titulo-X.epub`. Validar contra `renombrados.tar.gz`.
- **3.2 textos (2p):** `ej2.sh` con cat/sed/awk (+`comm` con ficheros ordenados): `disco1/2.txt` − `malas.txt` → `TITULO TAMANO DISCO` ordenado en mayúsculas. Solo aquí valen temporales. Validar con `diff` vs `listado resultado.txt`.
- **3.3 paréntesis (2p):** `ej3.py` con función + `argparse` posicional, `línea SI|NO`.
- **3.4 contraseñas (4p):** `ej4.py`: `-c num` chequea (≥8, may/min/num/símbolo sin comillas/espacios, ≥4 letras con máx 2 iguales, ≥1 de cada clase), `-g num` genera (8–12 aleatorio, generar+descartar), `-f fichero`, grupo exclusivo argparse, funciones + comentarios. Validar con `pruebas/ej4/contrasenas*.txt` (1000 casos; el guion/vídeos dicen "ej5", errata: es `ej4`).

Entrega: `ej1.sh,ej2.sh,ej3.py,ej4.py` en **.tar.gz plano** por USC virtual + vídeos estilo ejemplos.
