#!/usr/bin/env python3
# Generador (-g num) y chequeador (-c num) de contrasenas
# Uso: ./ej4.py [-g num | -c num] [-f fichero]

import argparse
import random
import string
import sys

# Simbolos permitidos: los de string.punctuation sin comillas
SIMBOLOS = string.punctuation.replace("'", "").replace('"', "")
ALFABETO = string.ascii_letters + string.digits + SIMBOLOS


def es_valida(clave):
    """Comprueba los requisitos: 8+ caracteres, 4+ letras (max. 2 iguales),
    al menos 1 mayuscula, 1 minuscula, 1 numero y 1 simbolo."""
    if len(clave) < 8:
        return False
    mayusculas = 0
    minusculas = 0
    numeros = 0
    simbolos = 0
    for c in clave:
        if c in string.ascii_uppercase:
            mayusculas += 1
        elif c in string.ascii_lowercase:
            minusculas += 1
        elif c in string.digits:
            numeros += 1
        elif c in SIMBOLOS:
            simbolos += 1
        else:
            return False  # comillas, espacios u otros caracteres
        if c in string.ascii_letters and clave.count(c) > 2:
            return False  # letra repetida mas de 2 veces
    if mayusculas + minusculas < 4:
        return False
    return mayusculas >= 1 and minusculas >= 1 and numeros >= 1 and simbolos >= 1


def generar_una():
    """Genera cadenas aleatorias de 8 a 12 caracteres hasta que una es valida."""
    while True:
        longitud = random.randint(8, 12)
        candidata = ""
        for i in range(longitud):
            candidata += random.choice(ALFABETO)
        if es_valida(candidata):
            return candidata


def generar(numero, fichero):
    """Escribe NUMERO contrasenas en pantalla o en FICHERO."""
    if fichero is None:
        for i in range(numero):
            print(generar_una())
    else:
        f = open(fichero, 'w')
        for i in range(numero):
            f.write(generar_una() + "\n")
        f.close()


def chequear(numero, fichero):
    """Lee NUMERO contrasenas de teclado o de FICHERO y muestra SI o NO."""
    if fichero is None:
        f = sys.stdin
    else:
        f = open(fichero, 'r')
    for i in range(numero):
        linea = f.readline()
        if linea == "":
            break
        clave = linea.rstrip("\n")  # quitar el retorno del final
        if es_valida(clave):
            print(clave, "SI")
        else:
            print(clave, "NO")
    if fichero is not None:
        f.close()


def main():
    parser = argparse.ArgumentParser()
    grupo = parser.add_mutually_exclusive_group()  # -g y -c incompatibles
    grupo.add_argument("-g", type=int)
    grupo.add_argument("-c", type=int)
    parser.add_argument("-f")
    args = parser.parse_args()

    if args.g is not None:
        generar(args.g, args.f)
    elif args.c is not None:
        chequear(args.c, args.f)
    else:
        print(generar_una())  # sin parametros: una contrasena


if __name__ == "__main__":
    main()
