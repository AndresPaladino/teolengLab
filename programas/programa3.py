# -*- coding: utf-8 -*-
import re
import sys
from programa1 import programa1

def programa3(RutaFactura):
    
    #Importamos texto del pdf
    texto = programa1(RutaFactura)

    
    # Patrón de los datos
    # (\d+)\s+ para tomar todos los digitos de la cantidad y los espacios siguientes
    # (.*?)\s+ Necesario porque la descirpción contiene letras, digitos, espacios y caracteres especiales
    #           ? le dice que capture lo mínimo necesario hasta llegar al siguiente patrón
    # (\d+,\d{2})\s+(\d+,\d{2}) representa los precios individuales y totales
    
    #Patron
    patronDatos = r"(\d+)\s+(.*?)\s+(\d+,\d{2})\s+(\d+,\d{2})"
    
    #Busqueda
    datos = re.findall(patronDatos, texto)

    #Texto final
    res=""
    for compra in datos:

        #Datos
        cantidad = compra[0]
        desc = compra[1]
        precioUnidad = compra[2]
        total = compra[3]

        #Guardar
        res += f"Cant: {cantidad} |Desc: {desc} | {precioUnidad} c/u |Total:  {total}\n"
    
    #Desmarcar para eliminar el salto de linea final
    #res = res.rstrip("\n")
    
    return res

if __name__ == '__main__':
    entrada = sys.argv[1]  # archivo entrada (param)
    salida = sys.argv[2]   # archivo salida (param)    
 
    ret = programa3(entrada)      # ejecutar 
    
    f = open(salida, 'w')  # abrir archivo salida
    f.write(ret)           # escribir archivo salida
    f.close()              # cerrar archivo salida
