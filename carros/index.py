from modelo_deportivo import Carro_deportivo
from modelo_carro import Carro
from modelo_camion import Camion

objcarro=Carro("2003","negro","gasolina",4,)
objcarro_deportivo=Carro_deportivo("2026","gris","gasolina",2,"de carrera")
obj_camion=Camion("1933","negro","diesel",2,"Ciudad A","Ciudad B",150)

inf=objcarro.motor()
print(inf)
inf2=objcarro_deportivo.arranque()
print(inf2)
inf3=obj_camion.viaje()
print(inf3)


