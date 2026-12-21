from datetime import date

def prikaz_treninga():
    print("=====Spremljeni treninzi=====\n")
    for redni_broj, trening in enumerate(treninzi, start=1):
        for key, value in trening.items():
            if key == "naziv_tr":
                print(f"[{redni_broj}] {value.capitalize()}")
            elif key == "datum_tr":
                print(f"Datum: {value.strftime('%d.%m.%Y')}\n\n -----------------------------\n")
    print(f"""==============================
    Ukupno treninga: [{len(treninzi)}]
        """)

treninzi = [
{"naziv_tr": "prsa i leda", "datum_tr": date(2026, 5, 24)},
{"naziv_tr": "leđa", "datum_tr": date(2026, 7, 10)},
{"naziv_tr": "noge", "datum_tr": date(2026, 10, 12)},
{"naziv_tr": "seratus", "datum_tr": date(2026, 1, 21)},
{"naziv_tr": "biceps", "datum_tr": date.today()},
{"naziv_tr": "prsa", "datum_tr": date(2026, 1, 12)}
]


unos = input("Pretraži naziv treninga: ").lower()
count = 0
print("=====Pronađeni treninzi=====\n")
for trening in treninzi:
    if unos in trening["naziv_tr"]:
        print(f"{trening["naziv_tr"].capitalize()} {trening["datum_tr"].strftime('%d.%m.%Y')}\n\n -----------------------------\n")
        count += 1
    #elif unos not in trening["naziv_tr"]:
if count == 0:
    print("Nije pronađen trening pod tim nazivom")
        #Napraviti pretragu treninga po nazivu i prikaz istog, tj koji zadovoljavaju uvjete