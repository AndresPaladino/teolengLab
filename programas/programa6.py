# -*- coding: utf-8 -*-
import re
import sys
from programa4 import programa4
from programa2 import programa2
from programa5 import programa5

def programa6(RutaPdf,RutaXML):
    text = ""
    xml = programa4(RutaXML)
    fecha, monto = programa2(RutaPdf)
    
    regex1 = r'<BanTeng:Movimiento\s+TipoMov="(C|D)"\s+Importe="' + monto + r'"\s+Fecha="' + fecha + r'"[^>]*>\n?'
    regex2 = r'<BanTeng:TotalMovimientos>\s*(\d+)</BanTeng:TotalMovimientos>'
    total = re.search(regex2,xml)
    text = re.sub(regex1,"",xml, count=0, flags=0)
    if(programa5(RutaPdf,RutaXML)):
        text = re.sub(regex2,f"<BanTeng:TotalMovimientos>{int(total.group(1))-1}</BanTeng:TotalMovimientos>",text,count=0,flags=0)
    
    return text
 

if __name__ == '__main__':
    entrada_pdf = sys.argv[1]  # archivo entrada (param)
    entrada_xml = sys.argv[2]  # archivo entrada (param)
    salida = sys.argv[3]   # archivo salida (param)    
 
    ret = programa6(entrada_pdf,entrada_xml)      # ejecutar 
    
    f = open(salida, 'w', encoding='utf-8') # abrir archivo salida
    f.write(ret)           # escribir archivo salida
    f.close()              # cerrar archivo salida