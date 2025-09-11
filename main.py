#kirjutada programm, mis küsib nime ja vastab tervistusega

#Algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Väljastab tervitust: "Hello, <eesnimi>"
# Lõpp

first_name = input("Enter your first name:")
#print("Hello, " + first_name + "!")

#f-string
#print(f"Hello, {first_name}!")

#tehke nii, et programm küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitaks teda nime ja perekonnanimega.

family_name = input("Enter your last name:")
print(f"Hello, {first_name} {family_name}!")