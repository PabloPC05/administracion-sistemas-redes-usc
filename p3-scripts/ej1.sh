#!/bin/bash
# Genera las ordenes mv para pasar de tituloXautor.epub a autor-titulo-X.epub
# Uso: ls *.epub | ./ej1.sh | bash
sed -r 's/([^0-9]*)([0-9]+)(.*)\.epub/mv & \3-\1-\2.epub/'
