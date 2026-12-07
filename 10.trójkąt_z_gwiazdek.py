#print("Cześć", end="") #bez znaku końca linii

#print("Cześć" * 5) #powielenie 5 razy

print("Podaj wysokość:")
n = int(input())

for i in range(n):
    #Pierwszy sposób:
    #for j in range(i+1):
    #    print("*", end="")
    #print("")
    #Drugi sposób:
    print("*" * (i + 1))



