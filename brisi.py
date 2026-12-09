from datetime import date
import podatci


# treninzi = [
# {"naziv_tr": "Prsa", "datum_tr": date.today()},
# {"naziv_tr": "Leđa", "datum_tr": date.today()},
# {"naziv_tr": "Noge", "datum_tr": date.today()}
# ]


rbroj, key_naziv, value_naziv, key_datum, value_datum, treninzi = podatci.pod()
for i in treninzi:
    print(f"rbroj {rbroj}")




        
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