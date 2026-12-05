import random 
reponse = int(input("choisi un nombre maximal  :"))
ia = random.randint(1,reponse)
final = int(input("choisi ton nombre final :"))
if final == ia: 
    print("tu as gagnes")
elif final != ia: 
    print("vous avez perdu tout les deux perdu, le nombre de l'ia etait ", ia) 