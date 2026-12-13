from colorama import Fore, Style
#Kirjuta programm, mis küsib kasutajalt tema lemmikvärvi ja väljastab selle põhjal tema temperamendi.

#punane --> energiline
#roosa --> romantik
#roheline --> rahulik
#sinine --> keskendunud
#muu --> imeline ükssarvik

color = input("Sisesta oma lemmikvärv:").lower()  # kõik tähed väiksed

# if color == "punane":                        #  = salvestamine //  == tingumiuse kontroll 
    # print("Sa oled energeline inimene!")
# elif color == "roosa":
    # print("Sa oled romantik!")
# elif color == "roheline":
    # print("Sa oled rahulik inimene!")
# elif color == "sinine":
    # print("Sa oled keskendunud inimene!")
# elif color == "valge"
   # print ("Sa oled loominguline inimene!")    
# else:
    # print("Sa oled imeline ükssarvik!")

match color:                                                                        # pattern matching; multiple conditions  
    case "punane":                                                                   # case - juhul kui on 
        print(Fore.RED + "Sa oled energeline inimene!" + Style.RESET_ALL)   
    case "roosa":
        print(Fore.MAGENTA + "Sa oled romantik!" + Style.RESET_ALL)
    case "roheline":
        print(Fore.GREEN + "Sa oled rahulik inimene!" + Style.RESET_ALL)
    case "sinine":
        print(Fore.BLUE + "Sa oled keskendunud inimene!" + Style.RESET_ALL)
    case "valge":
        print(Fore.WHITE + "Sa oled loominguline inimene!" + Style.RESET_ALL)
    case _:
        print(Fore.CYAN + "Sa oled imeline ükssarvik!" + Style.RESET_ALL)
        
