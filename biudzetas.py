from models.pajamu_irasas import PajamuIrasas
from models.islaidu_irasas import IslaiduIrasas
import pickle

class Biudzetas:
    def __init__(self):
        self._zurnalas = self._nuskaityti()

    def _nuskaityti(self):
        try:
            with open("zurnalas.pkl", 'rb') as file:
                zurnalas = pickle.load(file)
        except FileNotFoundError:
            zurnalas = []
        return zurnalas

    def _irasyti(self):
        with open("zurnalas.pkl", 'wb') as file:
            pickle.dump(self._zurnalas, file)

    def prideti_pajamu(self, suma, moketojas):
        irasas = PajamuIrasas(suma, moketojas)
        self._zurnalas.append(irasas)
        self._irasyti()

    def prideti_islaidu(self, suma, nupirkta):
        irasas = IslaiduIrasas(suma, nupirkta)
        self._zurnalas.append(irasas)
        self._irasyti()

    def atspausdinti_zurnala(self):
        for irasas in self._zurnalas:
            print(irasas)

    def gauti_balansa(self):
        suma = 0
        for irasas in self._zurnalas:
            if type(irasas) is PajamuIrasas:
                suma += irasas.suma
            if type(irasas) is IslaiduIrasas:
                suma -= irasas.suma
        print("Balansas:", suma)
        return suma