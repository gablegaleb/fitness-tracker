from datetime import date
def pod():
    treninzi = [
    {"naziv_tr": "Prsa", "datum_tr": date.today()},
    {"naziv_tr": "Leđa", "datum_tr": date.today()},
    {"naziv_tr": "Noge", "datum_tr": date.today()}
    ]
    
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

    return(redni_broj, key_naziv, value_naziv, key_datum, value_datum, treninzi)