from modelo_botella import Botella
from modelo_botella_plastico import Botella_plastico
from modelo_cristal import Cristal
#++++++++++++++++++++++ codigo principal+++++++++++++++++++++++++++
# hacer el objeto
obj_botella = Botella("plastico", "2L", "redonda")
obj_botella.material #atributo
dato_atributo = obj_botella.get_material() # el encapsulamiento
dato_liquido = obj_botella.contener_liquido("coca_cola")
print(dato_liquido)

obj_plastico = Botella_plastico("plastico", "3L", "circular", "azul", "1m")
inf = obj_plastico.imprimir_datos()
print(inf)

obj_botella_cristal = Cristal("cristal", "500ml", "cuadrada", "alta")
info_cristal = obj_botella_cristal.imprimir_datos()
print(info_cristal)