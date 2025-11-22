#Base del personaje
class Personaje:
    def __init__(self, rol, acciones):
        self.rol = rol
        self.acciones = acciones  # Definición del comportamienro a inyectar (DI)

    def Habilidades(self):
        return self.acciones.hacer()

    def Presentar(self):
        return f"Soy un {self.rol} juguemos juntos"
