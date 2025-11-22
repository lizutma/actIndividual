class Accion:
    def hacer(self):
        raise NotImplementedError()

class AccionGuerrero(Accion):
    def hacer(self):
        return "¡Atacar!"

class AccionAgricultor(Accion):
    def hacer(self):
        return "¡Cultivar!"
