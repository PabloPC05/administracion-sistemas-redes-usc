#!/usr/bin/env python3
# Script para crear cuentas de usuario en el sistema segun su departamento y rol

import argparse
import sys
import pwd
import grp
import subprocess
from passlib.hash import md5_crypt

# Genera una clave aleatoria de entre 8 y 11 caracteres leyendo de /dev/urandom
def generar_clave():
    caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!#$%&()*+,-./:;<=>?@[\\]^_{|}~"
    f = open("/dev/urandom", "rb")
    datos = f.read(12)
    f.close()

    longitud = 8 + (datos[0] % 4)
    clave = ""
    for i in range(1, longitud + 1):
        clave += caracteres[datos[i] % len(caracteres)]
    return clave

# Dejamos dos lineas en blanco al principio para separar la salida
print("")
print("")

# Lectura de argumentos
parser = argparse.ArgumentParser(description="Crea usuarios")
parser.add_argument("-u", metavar="U", help="usuario")
parser.add_argument("-d", metavar="D", help="departamento")
parser.add_argument("-p", metavar="P", help="clave")

grupo_rol = parser.add_mutually_exclusive_group()
grupo_rol.add_argument("-j", action="store_true", help="jefe")
grupo_rol.add_argument("-e", action="store_true", help="empleado")

args = parser.parse_args()

# Comprobamos que se pasen usuario y departamento
if not args.u or not args.d:
    print("Error. No se ha indicado usuario y/o departamento")
    parser.print_help()
    sys.exit(1)

usuario = args.u
dpto = args.d

# Comprobamos que el usuario no exista ya
try:
    pwd.getpwnam(usuario)
    print("Error. El usuario " + usuario + " existe")
    sys.exit(1)
except KeyError:
    pass

# Comprobamos que exista el grupo del departamento
try:
    grp.getgrnam(dpto)
except KeyError:
    print("Error al crear el usuario " + usuario)
    sys.exit(1)

# Si no se indica -j, se crea como empleado
if args.j:
    grupo_sec = "jefes"
else:
    grupo_sec = "empleados"

# Si no se pasa contraseña, generamos una aleatoria
if args.p is not None:
    clave = args.p
else:
    clave = generar_clave()

home_dir = "/home/" + dpto + "/" + usuario
gecos = usuario + "," + dpto
clave_cifrada = md5_crypt.hash(clave)

# Creamos el usuario con su home, grupos, campo GECOS, bash y clave cifrada
res = subprocess.call([
    "useradd", "-m", "-d", home_dir, "-g", dpto, "-G", grupo_sec,
    "-c", gecos, "-s", "/bin/bash", "-p", clave_cifrada, usuario
])
if res != 0:
    print("Error al crear el usuario " + usuario)
    sys.exit(1)

# Permisos 755 en el directorio personal
if subprocess.call(["chmod", "755", home_dir]) != 0:
    print("Error al crear el usuario " + usuario)
    sys.exit(1)

# Caducidad de la contraseña a 30 dias y aviso 10 dias antes
devnull = open("/dev/null", "w")
res = subprocess.call(["passwd", "-x", "30", "-w", "10", usuario], stdout=devnull)
devnull.close()
if res != 0:
    print("Error al crear el usuario " + usuario)
    sys.exit(1)

# Mostramos los datos del usuario creado
print("Usuario creado satisfactoriamente")
print("user:  " + usuario)
print("dep:   " + dpto)
print("clave: " + clave)
print("home:  " + home_dir)
print("gecko: " + gecos)
print("grupo: " + grupo_sec)
print("opciones de la contrasena puestas correctamente")

# Creamos los enlaces simbolicos dentro del home del usuario
if subprocess.call(["ln", "-s", "/home/" + dpto + "/work", home_dir + "/work"]) != 0:
    print("Error al crear el usuario " + usuario)
    sys.exit(1)
print("creado /home/" + dpto + "/work")

if subprocess.call(["ln", "-s", "/home/comun", home_dir + "/comun"]) != 0:
    print("Error al crear el usuario " + usuario)
    sys.exit(1)
print("creado /home/comun")

if args.j:
    if subprocess.call(["ln", "-s", "/home/comun/comunJefes", home_dir + "/comunJefes"]) != 0:
        print("Error al crear el usuario " + usuario)
        sys.exit(1)
    print("creado /home/comun/comunJefes")
