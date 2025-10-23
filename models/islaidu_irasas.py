from models.irasas import Irasas

class IslaiduIrasas(Irasas):
    def __init__(self, suma, nupirkta):
        super().__init__(suma)
        self.nupirkta = nupirkta

    def __repr__(self):
        return f"Išlaidos: {self.suma} ({self.nupirkta}) - {self.data}"