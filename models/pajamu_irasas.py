from models.irasas import Irasas

class PajamuIrasas(Irasas):
    def __init__(self, suma, moketojas):
        super().__init__(suma)
        self.moketojas = moketojas

    def __repr__(self):
        return f"Pajamos: {self.suma} ({self.moketojas}) - {self.data}"