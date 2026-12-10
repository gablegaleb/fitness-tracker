from datetime import date


treninzi = [
{"naziv_tr": "Prsa", "datum_tr": date.today()},
{"naziv_tr": "Leđa", "datum_tr": date.today()},
{"naziv_tr": "Noge", "datum_tr": date.today()}
]
    
print("=====Spremljeni treninzi=====")
for redni_broj, trening in enumerate(treninzi, start=1):
    for key, value in trening.items():
        if key == "naziv_tr":
            print(f"[{redni_broj}] {value}")
        elif key == "datum_tr":
            key = "datum"
            print(f"Datum: {value.strftime('%d.%m.%Y')}\n\n -----------------------------\n")
print(f"""==============================
Ukupno treninga: [{len(treninzi)}]
        """)
    


#         elif opcija == "2":
#             if len(treninzi) == 0:
#                 print("Trenuntno nema spremljenih treninga!")
#                 continue

#             print("=====Spremljeni treninzi=====")
#             for rbroj, trening in enumerate(treninzi, start=1):
#                 for stavka, podatak in trening.items():
#                     if stavka == "naziv_tr":
#                         print(f"[{rbroj}] {podatak.capitalize()}")
#                     elif stavka == "datum_tr":
#                         print(f"Datum: {ftime}\n\n -------------------\n")
#             ftime = podatak.strftime("%d.%m.%Y")

#             print(f"""============================
# Ukupno treninga: [{len(treninzi)}]
#         """)