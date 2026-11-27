meme_dict = {
            "CRINGE": "Coś wyjątkowo dziwnego lub zawstydzającego",
            "LOL": "Częsta reakcja na coś zabawnego",
            "RODNIK": "Związek który ma niesparowany wolny elektron",
            "WODOROTLENKI": "Związki metali z grupą OH-",
            "BUFOR": "Mieszanina słabego kwasu i sprzężonej z nim zasady utrzymująca stałe pH"
            }
for i in range(5):
    word = input("Wpisz słowo, którego nie rozumiesz (używaj wielkich liter!): ")
    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("Nie ma takiego klucza.")
