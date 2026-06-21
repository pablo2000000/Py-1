import random 

znaki = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
dlugosc = int(input("podaj długość hasła"))
haslo = ""

for i in range(dlugosc):
    haslo += random.choice(znaki)


print(haslo)