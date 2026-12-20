from datetime import date



treninzi = [
{"naziv_tr": "Prsa", "datum_tr": date(2026, 5, 24)},
{"naziv_tr": "Leđa", "datum_tr": date(2026, 7, 10)},
{"naziv_tr": "Noge", "datum_tr": date(2026, 10, 12)},
{"naziv_tr": "Seratus", "datum_tr": date(2026, 1, 21)},
{"naziv_tr": "Biceps", "datum_tr": date.today()}
]

#unos = input("Pretraži naziv treninga: ")
for trening in treninzi:
    for i in trening["naziv_tr"]:
        print(trening)
    #if any(naziv in unos for naziv in trening["naziv_tr"]):
        #print(trening)



# text_trening = [print("=====Spremljeni treninzi=====\n")
#         for redni_broj, trening in enumerate(treninzi, start=1):
#             for key, value in trening.items():
#                 if key == "naziv_tr":
#                     print(f"[{redni_broj}] {value}")
#                 elif key == "datum_tr":
#                     print(f"Datum: {value.strftime('%d.%m.%Y')}\n\n -----------------------------\n")
#         print(f"""==============================
#     Ukupno treninga: [{len(treninzi)}]
#         """)]

# print(text_trening)

# if len(treninzi) == 0:
#     print("Trenuntno nema spremljenih treninga!")
#     #continue
        
# print("=====Spremljeni treninzi=====\n")
# treninzi.sort(key=lambda datum: datum["datum_tr"])
# for redni_broj, trening in enumerate(treninzi, start=1):
#     for key, value in trening.items():
#         if key == "naziv_tr":
#             print(f"[{redni_broj}] {value}")
#         elif key == "datum_tr":
#             print(f"Datum: {value.strftime('%d.%m.%Y')}\n\n -----------------------------\n")
# print(f"""==============================
# Ukupno treninga: [{len(treninzi)}]
#         """)


