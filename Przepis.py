przepis = open("Przepis.txt", "w", encoding="utf-8")
jajka = int(input("Ile masz jajek?: "))
maslo = int(input("Ile masz masła(g)?: "))
if jajka >= 4 and maslo >= 250:
    przepis.write("Mozesz zrobic murzynka:\n")
    przepis.write("""
    ½ szklanki mleka lub wody (125ml)
    3 kopiate łyżki kakao
    1,5 szklanki cukru (300g)
    250g masła lub margaryny
    4 jajka
    1,5 szklanki mąki pszennej (225g)
    2 łyżeczki proszku do pieczenia
    """)
    print("Przepis zapisany w pliku tekstowym")
elif jajka < 4:
    print("Masz za mało jajek")
    przepis.write("Masz za mało jajek")
elif maslo < 250:
    print("Masz za malo masla")
    przepis.write("Masz za mało masla")
przepis.close()