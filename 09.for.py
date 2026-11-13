
print("Ile liczb chcesz podać liczb:")
ilosc = int(input())

suma = 0
print("Podaj je:")
for i in range(ilosc):
    a = int(input())
    suma += a

print("Suma wynosi: ", suma)