# nombre1 = float(input("entrer le premier nombre! :"))
# nombre2 = float(input("entrer le deuxieme nombre!:"))
# choix_operation = input("veuillez choisir une operation (+ , - , * , /):")
# def calculatrice():
#     if choix_operation == "+":
#      return nombre1 + nombre2
#     elif choix_operation == "-":
#        return nombre1 - nombre2
#     elif choix_operation == "*":
#        return nombre1*nombre2
#     elif choix_operation == "/":
#        return nombre1 / nombre2
#     elif nombre1%2 ==0:
#        print("l'operation it is impossible ")
#     else:
#        print("choix invalide !")
# print(calculatrice())

# Créer une fonction qui vérifie si une chaîne respecte un format d’email valide.



# def validation_email(email):
#    if "@"in email and "."in email and " " not in email:
#       return True
#    else:
#       return False

# email = input("Entrer votre email ! :")

# if validation_email(email):
#     print("Email coorect!")
# else:
#     print("Email erroné !")



player_gamers =["Messi", "Ronaldo","mbappe","neymar","ballotelli"]
print(player_gamers[3])
player_gamers.append("pedri")
print(player_gamers)
player_gamers.extend(["souarez", "barcola"])
player_gamers.remove("Messi")
print(player_gamers)
player_gamers.pop(2)
print(player_gamers)