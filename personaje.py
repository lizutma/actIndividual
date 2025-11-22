#Base del personaje
class Peronaje:
    def __init__(self, rol, acciones):
        self.rol = rol
        self.acciones = acciones  # Definición del comportamienro a inyectar (DI)

    def Habilidades(self):
        return self.acciones.hacer()
