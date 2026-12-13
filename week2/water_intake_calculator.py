goal = 8
water = int(input("Mitu klaasi vett sa oled täna joonud?:"))

percent = (water/goal) * 100
print(f"{percent}%")

if percent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent < 100: 
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")

