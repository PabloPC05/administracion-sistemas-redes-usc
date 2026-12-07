#!/usr/bin/env python3
# Dice si cada linea de un fichero es una secuencia de parentesis balanceada
# Uso: ./ej3.py fichero.txt

import argparse


def balanceada(secuencia):
    """'(' suma 1 y ')' resta 1: es valida si nunca baja de 0 y acaba en 0."""
    nivel = 0
    for caracter in secuencia:
        if caracter == '(':
            nivel += 1
        elif caracter == ')':
            nivel -= 1
        if nivel < 0:
            return False
    return nivel == 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fichero")
    args = parser.parse_args()

    f = open(args.fichero, 'r')
    for linea in f:
        secuencia = linea.rstrip("\n")
        if balanceada(secuencia):
            print(secuencia, "SI")
        else:
            print(secuencia, "NO")
    f.close()


if __name__ == "__main__":
    main()
