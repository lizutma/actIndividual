from personaje import Personaje
from acciones import AccionAgricultor, AccionGuerrero

class Personaje_Factory:
    def crear_personaje(self, tipo):
        if tipo == "agricultor":
            return Personaje("Agricultor", AccionAgricultor())   #inyección de dependencias

        if tipo == "guerrero":
            return Personaje("Guerrero", AccionGuerrero())     
        
        raise ValueError("Rol de personaje invalido")
