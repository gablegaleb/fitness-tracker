from datetime import date

def sortdatum(datum):
    return datum["datum_tr"]

def sortnaziv(trening):
    return trening["naziv_tr"]


treninzi = [
{"naziv_tr": "Prsa", "datum_tr": date(2026, 5, 24)},
{"naziv_tr": "Leđa", "datum_tr": date(2026, 12, 10)},
{"naziv_tr": "Noge", "datum_tr": date(2026, 10, 12)},
{"naziv_tr": "Biceps", "datum_tr": date.today()}
]



while True:
    trening = {
        "naziv_tr": "",
        "datum_tr": ""
    }
    print("--Fitnes tracker--")
    print("\n1. Dodaj trening \n2. Prikaži treninge \n3. Izbriši trening \n4. Izlaz \n")
    opcija = input("Odaberi opciju: ")
    


    if opcija == "1":
        print("Odabrano: Dodaj trening")
        naziv_unos = input("Unesi naziv treninga: ")
        datum = date.today()
        if len(naziv_unos) < 1:
            print("Polje ne može biti prazno!")

        else:
            trening["naziv_tr"] = naziv_unos
            trening["datum_tr"] = datum
            treninzi.append(trening)

    elif opcija == "2":
        

        
        if len(treninzi) == 0:
            print("Trenuntno nema spremljenih treninga!")
            continue

        while True:
            print("\n1. Prikaži treninge \n2. Pretraži treninge \n3. Sortiraj treninge \n4. Nazad \n")
            opcija = input("Odaberi opciju: ")
            if opcija == "1":
                break

            elif opcija == "2":
                break

            elif opcija == "3":

                while True:
                    sortirano = input("Kako želite sortirati listu(normalno(norm)/prema datumu(datum)/prema nazivu(naziv))").lower()
                
                    if any(rijec in sortirano for rijec in ["norm", "normalno"]):
                        print("Sort: prazno")
                        break
                
                    elif any(rijec in sortirano for rijec in ["datum", "vrijeme"]):
                        treninzi.sort(key=lambda datum: datum["datum_tr"])
                        print("Sort: datum")
                        break
                
                    elif any(rijec in sortirano for rijec in ["naziv", "ime"]):
                        print("Sort: naziv")
                        treninzi.sort(key=lambda naziv: naziv["naziv_tr"])
                        break
                
                    else:
                        print("Niste odabrali ispravan filter!")
                break

            elif opcija == "4":
                continue

            

        print("=====Spremljeni treninzi=====\n")
        for redni_broj, trening in enumerate(treninzi, start=1):
            for key, value in trening.items():
                if key == "naziv_tr":
                    print(f"[{redni_broj}] {value}")
                elif key == "datum_tr":
                    print(f"Datum: {value.strftime('%d.%m.%Y')}\n\n -----------------------------\n")
        print(f"""==============================
    Ukupno treninga: [{len(treninzi)}]
        """)




    elif opcija == "3":
        print("Odaberi trening koji želite obrisati:")
        brisanje = int(input()) - 1
        print(f"Trening {treninzi[brisanje]['naziv_tr']} obrisan")
        treninzi.pop(brisanje)


    elif opcija == "4":
        print("Izašli ste iz aplikacije!")
        break

    else:
        print("Neispravan odabir!")