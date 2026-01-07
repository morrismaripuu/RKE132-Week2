perekonnanimi = input("Sisesta oma perekonnanimi: ")
sugu = input("Sisesta oma sugu (mees/naine): ") 

if sugu == "mees":
    print(f"Tere, härra {perekonnanimi}!")
elif sugu == "naine":
    print(f"Tere, proua {perekonnanimi}!")
else:
    print(f"Tere tulemast, {perekonnanimi}! (sugu ei olegi tähtis).")

