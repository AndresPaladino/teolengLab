# -*- coding: utf-8 -*-
import re
import sys
from programa1 import programa1

def programa2(RutaFactura):
    
    #Leemos el texto con el programa1
    texto = programa1(RutaFactura)

    #Patrones
    patronFecha = r"FECHA:\s*(\d{2})(-|/)(\d{2})(-|/)(\d{4})"
    patronMonto = r"BANCARIO\s*(\d+),(\d{2})"

    #Busqueda
    texFecha = re.search(patronFecha, texto)
    texMonto = re.search(patronMonto, texto)

    #Textos extraídos
    fecha = f"{texFecha.group(5)}-{texFecha.group(3)}-{texFecha.group(1)}" 
    monto = f"{texMonto.group(1)},{texMonto.group(2)}"

    return fecha, monto
  

if __name__ == '__main__':
    entrada = sys.argv[1]  # archivo entrada (param)
    salida = sys.argv[2]   # archivo salida (param)
    
    fecha,monto = programa2(entrada)      # ejecutar 
    ret =f"Fecha: {fecha} | Monto: {monto}"
    f = open(salida, 'w')  # abrir archivo salida
    f.write(ret)           # escribir archivo salida
    f.close()              # cerrar archivo salida
