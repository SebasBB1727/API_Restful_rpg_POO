class BaseDatosMemoria:
    _instancia = None
    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            print("Base de datos inicializada correctamente")
        return cls._instancia

    def __init__(self):
        if not hasattr(self, "_inicializado"):
            self.aventureros = {}

            print("Lista inicializada")
            self._inicializado = True