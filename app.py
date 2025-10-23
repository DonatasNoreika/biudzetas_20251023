from biudzetas import Biudzetas

biudzetas = Biudzetas()

while True:
    choice = int(input("1 - peržiūrėti, 2 - pridėti pajamų, 3 - pridėti išlaidų, 4 - balansas, 0 - išeiti: "))
    match choice:
        case 1:
            biudzetas.atspausdinti_zurnala()
        case 2:
            suma = float(input("Suma: "))
            moketojas = input("Mokėtojas: ")
            biudzetas.prideti_pajamu(suma, moketojas)
        case 3:
            suma = float(input("Suma: "))
            nupirkta = input("Nupirkta: ")
            biudzetas.prideti_islaidu(suma, nupirkta)
        case 4:
            biudzetas.gauti_balansa()
        case 0:
            break
        case _:
            print("Nėra tokio pasirinkimo")