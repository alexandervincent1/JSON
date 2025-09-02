# import json
# json_data = '{"namn": "Bok", "pris": 150, "iLager": true}'

# apa = json.loads(json_data)
# print(apa)
# print(apa['namn'])

# # # json_data1 = '{"användarId": 101, "email": "test@exempel.com", "adress": {"gata": "Storgatan 1", "stad": "Stockholm"}}'
# # # apa1 = json.loads(json_data1)
# # # print(apa1['stad'])

# # dictionarybil = {"Märke": "Volvo", "Modell": "XC90", "År": 2020,"färg": "Blå"}

# # dictionarybil_json = json.dumps(dictionarybil)
# # print(dictionarybil_json)


import json
def Ladda_Kurser():

    # filnamn = 'rates.json'
    try:
        with open('rates.json','r', encoding="utf-8") as fil:

            kurser = json.load(fil)
            return kurser
    except FileNotFoundError:
        print(f"Fel:'{'rates.json'}' hittades inte ")
        return None
    except json.JSONDecodeError:
        print(f"Fel det gick inte läsa från '{'rates.json'}'")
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