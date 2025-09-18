#Veejoomise kalkulaator
""" Arstid soovitavad juua päevas 2 liitrit vett.
Kirjuta programm, mis küsib kasutajalt, kui palju klaase vett ta juba joonud on. Oletame, et üks klaas = 250 ml.
Programm arvutab, mitu protsenti päevanormist on täidetud, ja annab tagasisidet:
- Kui protsent < 50: väljasta: „Joo rohkem vett, keha vajab seda!“
- Kui protsent < 100: väljasta: „Tubli, jätka samas vaimus!“
- Kui protsent ≥ 100: väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“ 
"""
#Alusta programmi.
#Küsi kasutajalt: "Kui palju klaase vett te joonud olete?"
#Salvesta vastus muutujasse glass.
#Arvuta joodud vee kogus milliliitritesse (1 klaas = 250 ml).
#Arvuta, kui suur protsent päevanormist (2000 ml) on joodud.
#Väljasta protsent ekraanile.
#Kui protsent < 50: väljasta: „Joo rohkem vett, keha vajab seda!“
#Muidu kui protsent < 100: väljasta: „Tubli, jätka samas vaimus!“
#Muidu kui protsent ≥ 100: väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“
#Lõpeta programm.

""" glass = int(input("Kui palju klaase vett te joonud olete?"))
paevanorm_ml = 2000
glass_ml = 250
drunk_ml = glass * glass_ml
percent = (drunk_ml / paevanorm_ml) * 100
print(f"Oled täitnud {percent} % päevanormist.")
if percent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!") """