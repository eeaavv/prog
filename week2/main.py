"""Kirjutame koos programmi, mis küsib kasutajalt, mis päev on homme (tööpäev
või puhkepäev), ning väljastab vastuse põhjal sobiva sõnumi. Kasutaja sisestab 
ühe sõnua: "tööpäev".
või "puhkepäev".
Kui sisestus on "tööpäev", siis kuvatakse ekraanile tekst:
    Ma lähen magama, head ööd!
Kui sisetus on "puhkepäev"; kuvatakse ekraanile tekst:
Veel üks osa Netflixist
"""

# Alusta programmi.
# Küsi kasutajalt "Mis päev on homme" (tööpäev / puhkepäev)".
# Salvesta vastus muutujasse day.
# Kui day on võrdne sõnaga "puhkepäev", siis väljaste ekraanile: "Ma lähen
# magama, head ööd!"
# Muidu, kui day on võrdne sõnaga "puhkepäev", siis väljasta ekraanile:
# "Veel üks olsa Netflixist"
# Muidu (kui sisestus ei olnud õige), siis väljasta ekraanile: "Vale väärtus".
# Lõpeta programm.

# day = input("Mis päev on homme? (tööpäev/puhkepäev):")

# if day == "tööpäev":
    # print("Ma lähen magama, head ööd")
# elif day == "puhkepäev":
        # print("Veel üks osa Netflixist")
# else: 
        # print("Vale väärtus")
        
        
# Finantsnõustaja
"""Sa tahad osta endale uue iPhone 17 Pro ja sa oled otsustanud,
et krediiti ei võta. Selle asemel oled sa palganud range 
ja vastutustundliku finantsnõustaja programmi kujul.
Programm: 
    # küsib kui palju sul on praegu raha,
    # võrdleb seda iPhone 17 Pro hinnaga (nt 2500 eur)
    # ja annab sulle ratsionaalse soovituse."""
    
    
# print("Tere tulemast programmi 'Finantsnõustaja'!")
# print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")

# money = int(input("Kui palju raha sul on praegu?"))

# if money < 2500:
    # print("Sul pole veel piisavlat raha. Ole kannatlik ja kogu edasi!")
# elif money == 2500:
    # print("Palju õnne, saa saad osata uue iPhone 17!")
# else: 
    # print("Sa saad osta uue iPhone-i ja raha jääb ülegi!")

#Sammulugeja
""" Sul on eesmärk teha iga päev 10 000 sammu. Programm küsib kasutajalt,
mitu sammu ta on juba teinund, arvutab täitmise protsendi ja annab tagasisidet. 
- Kui protsent < 50: "Alles poolel teel, liigu edasi!"
- Kui protsent < 75: "Tubli, oled peaaegu kohal!"
. Kui protsent >= 100: "Palju õnne, oled oma eesmärgi täitnud!"
"""

goal = 10000
steps = int(input("Mitu sammu oled juba teinud?:"))

percent = (steps/goal) * 100
print(f"{percent}%")

if percent < 50:
    print("Alles poolel teel, liigu edasi!")
elif percent < 75: #if else
        print("Tubli, oled peaaegu kohal!")
else:
    print("Palju õnne, oled oma eesmärgi täitnud!")

