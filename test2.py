# import json

# # Opening JSON file
# f = open('do.json')

# # returns JSON object as a dictionary
# data = json.load(f)

# # Iterating through the json list
# for i in data['rates']:
#     print(i)

# # Closing file
# f.close()


import os

import json
print("Nuvarande arbetsmapp:", os.getcwd())

def Ladda_Kurser():

    filnamn = os.path.join(os.path.dirname(__file__),'do.json')
    try:
        with open(filnamn,'r', encoding="utf-8") as fil:

            kurser = json.load(fil)
            return kurser
    except FileNotFoundError:
        print(f"Fel:'{filnamn}' hittades inte ")
        return None
    except json.JSONDecodeError:
        print(f"Fel det gick inte läsa från '{filnamn}'")
        return None
   

def omvandla(belopp, fran_valuta, till_valuta, kurser):
    alla_valutor = kurser['rates']
    if fran_valuta not in alla_valutor or till_valuta not in alla_valutor:
        print("Fel, ogiltig valuta")
        return None
    belopp_i_eur = belopp /alla_valutor[fran_valuta]
    slutgiltigt_belopp = belopp_i_eur * alla_valutor[till_valuta]
    return slutgiltigt_belopp, None
def main():
    kurser = Ladda_Kurser()
    if not kurser:
        return
    while True:
        try:
            belopp_str = input("Ange belopp att omvandla eller q för att avsluta programmet")
            if belopp_str.lower() == 'q':
                break
            belopp = float(belopp_str)
            fran_valuta = input("Ange från-valuta (USD,JPY.GBP,Sek)").upper()
            till_valuta = input("Ange till-valuta (USD,JPY.GBP,Sek)").upper()

            resultat, felmeddelande = omvandla(belopp, fran_valuta, till_valuta, kurser)
            if felmeddelande:
                print(felmeddelande)
            else:
                print(f"{belopp:.2f}{fran_valuta} är {resultat:.2f}{till_valuta}")
        except ValueError:
            print("Fel ange ett nummer")
        except KeyError:
            print("Fel valutan du skrev finns inte")
if __name__ == "__main__":
    main()