from datetime import date



treninzi = [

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
        trening["naziv_tr"] = naziv_unos
        trening["datum_tr"] = datum
        treninzi.append(trening)

    elif opcija == "2":
        if len(treninzi) == 0:
            print("Trenuntno nema spremljenih treninga!")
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