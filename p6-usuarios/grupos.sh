#!/bin/bash
# Crea los grupos y directorios de los departamentos de la empresa

departamentos="gerencia administracion programacion sistemas comercial rrhh contabilidad"

echo "CREAMOS GRUPOS Y DIRECTORIOS"

# Grupos de departamento y grupos generales
for dpto in $departamentos; do
    groupadd "$dpto"
done
groupadd jefes
groupadd empleados

# Directorios de cada departamento y su carpeta compartida work
for dpto in $departamentos; do
    mkdir "/home/$dpto"
    chown "root:$dpto" "/home/$dpto"
    chmod 750 "/home/$dpto"

    mkdir "/home/$dpto/work"
    chown "root:$dpto" "/home/$dpto/work"
    chmod 770 "/home/$dpto/work"
done

# Carpetas comunes (con sticky bit para que solo borre el dueño)
echo "CREAMOS EL DIRECTORIO COMUN"
mkdir /home/comun
chown root:root /home/comun
chmod 1777 /home/comun

mkdir /home/comun/comunJefes
chown root:jefes /home/comun/comunJefes
chmod 1770 /home/comun/comunJefes
