# -*- coding: utf-8 -*-
import re
import sys
from programa2 import programa2
from programa4 import programa4
from programa5 import programa5

def programa6(RutaPdf, RutaXML):
    xml_text = programa4(RutaXML)

    encontrado = programa5(RutaPdf, RutaXML)
    if not encontrado:
        return xml_text

    fecha, monto = programa2(RutaPdf)

    patron_mov = r'<BanTeng:Movimiento\s+TipoMov="C"\s+Importe="' + re.escape(monto) + r'"\s+Fecha="' + re.escape(fecha) + r'"[^/]*/>\s*\r?\n'
    text = re.sub(patron_mov, '', xml_text, count=1)

    def decrementar(m):
        return f'<BanTeng:TotalMovimientos>{int(m.group(1)) - 1}</BanTeng:TotalMovimientos>'

    text = re.sub(r'<BanTeng:TotalMovimientos>(\d+)</BanTeng:TotalMovimientos>', decrementar, text)

    return text
 

if __name__ == '__main__':
    entrada_pdf = sys.argv[1]  # archivo entrada (param)
    entrada_xml = sys.argv[2]  # archivo entrada (param)
    salida = sys.argv[3]   # archivo salida (param)    
 
    ret = programa6(entrada_pdf,entrada_xml)      # ejecutar 
    
    f = open(salida, 'w', encoding='cp1252')  # abrir archivo salida
    f.write(ret)           # escribir archivo salida
    f.close()              # cerrar archivo salida
