# P3 — Guía de entrega (límite: 25-oct 23:59)

Lo que hay que hacer, paso a paso, copiando lo que se ve y se oye en los 4 vídeos de ejemplo
(`docs/originales/1765833..1765836_entrega3.*.mp4`). Única diferencia con ellos: allí el script de
contraseñas se llama `ej5.py`; aquí es **`ej4.py`** y sus datos están en **`pruebas/ej4/`**.

## 0. En Windows: crear el tarball (desde `p3-scripts`, Git Bash)
```bash
git -c core.autocrlf=false archive --format=tar.gz -o p3.tar.gz HEAD: ej1.sh ej2.sh ej3.py ej4.py
tar -tzf p3.tar.gz        # deben salir solo los 4 nombres, sin carpetas
```
No copiar los scripts a mano desde esta carpeta: en Windows tienen saltos de línea CRLF y en Linux fallan.
Este mismo `p3.tar.gz` es el que se entrega.

## 1. Pasar los ficheros a la MV
```bash
sftp -P 2222 usuario@localhost      # cliente1 (usuario = el tuyo)
put p3.tar.gz
put ../docs/originales/1765832_pruebas.tar.gz
bye
```

## 2. Preparar la carpeta en la MV (igual que en los vídeos: scripts + `pruebas/`)
```bash
mkdir ~/practica3 && cd ~/practica3
tar -xzf ~/p3.tar.gz
tar -xzf ~/1765832_pruebas.tar.gz
ls            # ej1.sh ej2.sh ej3.py ej4.py pruebas
```
Haz un ensayo completo de los 4 vídeos sin grabar. Después borra `~/practica3` y vuelve a prepararla,
para que el 3.1 empiece con los `.tar.gz` sin descomprimir.

## 3. Grabar los 4 vídeos (~2 min cada uno, imagen + voz)
Los ejemplos se ven en una terminal y se oye a alguien explicando lo que hace. El guion pide hacerlo
"tal como se muestra en los vídeos de ejemplo", así que conviene hablar.
El *Recording* de VirtualBox probablemente no graba tu micrófono. Para que salga tu voz, graba la
ventana de la MV desde Windows: **Win+Alt+R** (Barra de juegos, con el micro activado) u OBS.

### Vídeo 3.1 — sed
```bash
cd ~/practica3/pruebas/ej1
ls                                  # ebooks.tar.gz renombrados.tar.gz
tar -zxvf ebooks.tar.gz
tar -zxvf renombrados.tar.gz
cp ../../ej1.sh ebooks
cd ebooks
ls                                  # nombres originales: tituloXautor.epub
ls *.epub | ./ej1.sh | bash
ls                                  # nombres nuevos: autor-titulo-X.epub
ls ../renombrados                   # la solución: deben coincidir
```
Qué decir: tengo aquí los scripts y las pruebas del Campus; descomprimo los libros y la solución;
copio el script en `ebooks`; lo ejecuto como dice el enunciado (listo, se lo paso al script y el
resultado a `bash`); ahora aparece primero el autor; comparo con la solución y coinciden.

### Vídeo 3.2 — discos de películas
```bash
cd ~/practica3
ls pruebas/ej2/
./ej2.sh pruebas/ej2/disco1.txt pruebas/ej2/disco2.txt pruebas/ej2/malas.txt
./ej2.sh pruebas/ej2/disco1.txt pruebas/ej2/disco2.txt pruebas/ej2/malas.txt > salida.txt
diff salida.txt pruebas/ej2/listado_resultado.txt     # no sale nada = correcto
```
Qué decir: dos listados que junto quitando los de `malas.txt`; sale ordenado, en mayúsculas y con
tres campos (título, tamaño, disco); lo guardo y el `diff` no muestra nada, así que coincide.
Si el `diff` mostrara diferencias solo de orden, repite con `LC_ALL=es_ES.UTF-8 ./ej2.sh ...`.

### Vídeo 3.3 — paréntesis
```bash
cd ~/practica3
ls pruebas/ej3/
cat pruebas/ej3/fichero.txt
./ej3.py pruebas/ej3/fichero.txt
./ej3.py pruebas/ej3/fichero.txt > miresultado.txt
diff miresultado.txt pruebas/ej3/resultado.txt
```
Qué decir: cada línea es una secuencia de paréntesis; primero hay que abrir y luego cerrar; esta
(`)(`) empieza cerrando y no vale; guardo la salida y el `diff` no da diferencias.

### Vídeo 3.4 — contraseñas
```bash
cd ~/practica3
./ej4.py                            # una contraseña aleatoria
./ej4.py -g 3                       # tres
./ej4.py -c 3                       # escribir: Pataca / Pataca2012 / P&ate201  ->  NO / NO / SI
./ej4.py -c 3 -g 3                  # error: -g y -c no se permiten a la vez
less pruebas/ej4/contrasenas.txt    # salir con q
./ej4.py -c 1000 -f pruebas/ej4/contrasenas.txt
./ej4.py -c 1000 -f pruebas/ej4/contrasenas.txt > /tmp/salida.txt
diff /tmp/salida.txt pruebas/ej4/contrasenas_chequeadas.txt
./ej4.py -g 10
./ej4.py -g 1000 -f /tmp/salida.txt
./ej4.py -c 1000 -f /tmp/salida.txt  # todas SI
```
Qué decir: sin opciones genera una; `-g` genera N; `-c` comprueba N (la 1.ª y la 2.ª no cumplen, la
3.ª sí); `-g` y `-c` son incompatibles; compruebo las 1000 de prueba y el `diff` no da diferencias;
genero 1000, las compruebo con mi script y todas dan SI.

## 4. Entregar (lo haces tú, en el Campus, tarea T3)
- `p3.tar.gz` (solo `.tar.gz`; rar/zip/7z restan puntos).
- Los 4 vídeos. Guárdalos en `../entregas/`, que no se sube a git.

## Checklist
- [ ] `p3.tar.gz` creado y comprobado con `tar -tzf`
- [ ] Ensayo en la MV: los 4 `diff` vacíos
- [ ] Vídeo 3.1  - [ ] Vídeo 3.2  - [ ] Vídeo 3.3  - [ ] Vídeo 3.4
- [ ] Subido al Campus antes de las 23:59
