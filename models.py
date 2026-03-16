class Arma:
    def __init__(self, nombre, danio):
        self.nombre = nombre
        self.danio = danio

class Aventurero:
    def __init__(self, nombre, clase_rpg, vida):
        self.nombre = nombre
        self.clase_rpg = clase_rpg
        self.vida = vida
        self.arma = None
        self.danio = None

    def traductor(self):
        return {
            "nombre": self.nombre,
            "clase_rpg": self.clase_rpg,
            "vida": self.vida,
            "arma": self.arma.nombre if self.arma else "sin arma",
            "danio": self.arma.danio if self.arma else 0
        }
class Guerrero(Aventurero):
    def __init__(self, nombre):
        super().__init__(nombre,"Guerrero",150)
        self.arma = Arma("Espada",35)

class Mago(Aventurero):
    def __init__(self, nombre):
        super().__init__(nombre,"Mago",100)
        self.arma = Arma("Baculo",40)
