# # kontrollime vormiga nime ja parooli
#
# username = input("Sisesta kasutajanimi:")
# password = input("Sisesta parool:")
#
# if username == "user":
#     if password == "1234":
#         print("Welcome!")
#     else:
#         print("Access denied")
# else:
#     print("Access denied")
#
# # and
#
# if username == "user" and password == "1234":
#     print ("Welcome!")
# else:
#     print("Access denied!")


# username = input("Enter username: ")
# password = input("Enter password: ")
#
# if username == "user" and password == "1234":
#     print("Welcome!")
# else:
#     print("Access denied")


# True and True - True
# True and False - False
# False and True - False
# False and False - False


# True or True - True
# True or False - True
# False and True - True
# False and False - False


#or

username = input("Enter username: ")
password = input("Enter password: ")

if username != "user" or password != "1234":
    print("Access denied!")
else:
    print("Welcome")
