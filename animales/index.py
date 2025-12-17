from modelo_animal import Animal
from modelo_animal_acuatico import AnimalAcuatico
from modelo_animal_terrestre import AnimalTerrestre
from modelo_insecto import insecto

obj_animal_acuatico = AnimalAcuatico("pez payaso", "15 cm", 2, "Amphiprioninae", "salada", 30)
obj_cocodrilo = AnimalAcuatico("cocodrilo", "5 m", 12, "Crocodylinae", "dulce", 20)
obj_pato = AnimalAcuatico("pato", "60 cm", 4, "Anas platyrhynchos", "dulce", 2)
obj_animal_terrestre = AnimalTerrestre("caballo", "1.6 m", 5, "Equus ferus caballus", "praderas", 60)
obj_insecto = insecto("escarabajo", "3 cm", 1, "Coleoptera", "duras", 6)

print(obj_animal_acuatico.imprimir())
print(obj_animal_acuatico.nadar())
print(obj_animal_acuatico.habitad())
print(obj_cocodrilo.imprimir())
print(obj_cocodrilo.nadar())
print(obj_cocodrilo.habitad())
print(obj_pato.imprimir())
print(obj_pato.nadar())
print(obj_pato.habitad())

print(obj_animal_terrestre.imprimir())
print(obj_animal_terrestre.mover())

print(obj_insecto.volar())
print(obj_insecto.caminar())
print(obj_insecto.imprimir())