#!/bin/bash
# Listado de peliculas de dos discos sin las de malas.txt
# Uso: ./ej2.sh disco1.txt disco2.txt malas.txt

tmpdisco1=/tmp/ej2_disco1.txt
tmpdisco2=/tmp/ej2_disco2.txt
tmptodas=/tmp/ej2_todas.txt
tmpmalas=/tmp/ej2_malas.txt

# Titulo, tamano y disco de cada pelicula, en mayusculas
awk '{ print $5, $3, "DISCO1" }' "$1" | tr '[:lower:]' '[:upper:]' > $tmpdisco1
awk '{ print $5, $3, "DISCO2" }' "$2" | tr '[:lower:]' '[:upper:]' > $tmpdisco2
cat $tmpdisco1 $tmpdisco2 | sort > $tmptodas
tr '[:lower:]' '[:upper:]' < "$3" | sort > $tmpmalas

# Lineas cuyo titulo no esta en la lista de malas
join -v 1 $tmptodas $tmpmalas

rm -f $tmpdisco1 $tmpdisco2 $tmptodas $tmpmalas
