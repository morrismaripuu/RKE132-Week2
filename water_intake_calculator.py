klaasid = int(input("Mitu klaasi vett oled täna joonud? "))

protsent = (klaasid / 8) * 100

print(f"Oled täitnud {protsent}% päevasest veevajadusest.")

if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")