# -*- coding: utf-8 -*-
import re
import sys
from pypdf import PdfReader


def programa1(RutaPdf):
    
    #Lee el pdf
    reader = PdfReader(RutaPdf)
    texto = ""

    #Incerta las paginas en forma de texto
    for pagina in reader.pages:
        texto += pagina.extract_text()

    return texto


if __name__ == '__main__':
    entrada = sys.argv[1]  # archivo entrada (param)
    salida = sys.argv[2]   # archivo salida (param)
    
    ret = programa1(entrada)      # ejecutar 
    
    f = open(salida, 'w')  # abrir archivo salida
    f.write(ret)           # escribir archivo salida
    f.close()              # cerrar archivo salida
