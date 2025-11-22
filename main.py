# main.py
from factory_method import Personaje_Factory

factory = Personaje_Factory()

personaje1 = factory.crear_personaje("guerrero")
personaje2 = factory.crear_personaje("agricultor")

print(personaje1.Presentar())
print(personaje1.Habilidades())
print(personaje2.Presentar())
print(personaje2.Habilidades())  
