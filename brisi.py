from datetime import date


#def podatci():
treninzi = [
{"naziv_tr": "Prsa", "datum_tr": date.today()},
{"naziv_tr": "Leđa", "datum_tr": date.today()},
{"naziv_tr": "Noge", "datum_tr": date.today()}
]

# trening = {
#         "naziv_tr": "",
#         "datum_tr": ""
#     }



for redni_broj, trening in enumerate(treninzi, start=1):
    for key, value in trening.items():
        if key == "naziv_tr":
            key = "naziv"
            key_naziv = key
            value_naziv = value
        elif key == "datum_tr":
            key = "datum"
            key_datum = key
            value_datum = value
            #value = value.strftime("%d.%m.%Y")
        #print(key, value)

print(key_datum)
print(key_naziv)
print(value_datum)
print(value_naziv)
        
        
        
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










    #for a, b in i:
        #print(a, b)
        


    
# for i, trening in enumerate(treninzi, start=1):
#     for a, b in trening.items():
#         if i == "naziv_tr":
#             print(f"[{a}] {b.capitalize()}")
#         elif i == "datum_tr":
#             print(f"Datum: {b}\n\n -------------------\n")
