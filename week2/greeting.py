name = input("Mis on sinu perekonnanimi?:")
sex = input("Mis on sinu sugu (M/N)")

if sex == "M":
    print(f"Tere, härra {name}!")
elif sex == "N":
        print(f"Tere, proua {name}!")
else: 
        print(f"Tere tulemast, {name}! (sugu ei olegi tähtis)")
