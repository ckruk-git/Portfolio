import random

print("Symulator rzutu kostką")

while True:
    los = random.randint(1, 6)
    wybor = input("Wciśnij 1, żeby rzucić kostką lub 0, żeby zakończyć grę: ")

    if wybor == "0":
        print("Gra zakończona!")
        break
    elif wybor == "1":
        wybor_2 = input("Czy chcesz zgadnąć wylosowaną liczbę? tak/nie: ").lower()

        if wybor_2 == "tak":
            while True:
                pruba = int(input("Jaka to była liczba? "))
                if pruba == los:
                    print("Zgadłeś poprawnie! Brawo!")
                    break
                elif pruba > los:
                    print("Liczba jest mniejsza. Spróbuj ponownie:")
                elif pruba < los:
                    print("Liczba jest większa. Spróbuj ponownie:")

        elif wybor_2 == "nie":
            print("Wylosowana liczba to:", los)

    else:
        print("Niewłaściwy wybór, spróbuj ponownie.")