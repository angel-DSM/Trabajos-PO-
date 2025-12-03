from modelo_botella import Botella
from modelo_botella_plastico import Botella_plastico
#++++++++++++++++++++++ codigo principal+++++++++++++++++++++++++++
# hacer el objeto
obj_botella = Botella("plastico", "2L", "redonda")
obj_botella.material #atributo
dato_atributo = obj_botella.get_material() # el encapsulamiento
dato_liquido = obj_botella.contener_liquido("coca_cola")
print(dato_liquido)

obj_plastico = Botella_plastico("plastico", "3L", "circular", "azul", "1m")
