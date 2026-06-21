import random

szansa = 4
bot = random.randint(1, 6)
gracz = 0


for i in range(szansa):
    gracz = int(input("podaj liczbę"))
    if gracz == bot:
        print("zgadłeś")
        break
    if gracz > bot:
        print(" twoja liczba jest więkrza")
    else:
        print("twoja liczba jest mniejsza")

