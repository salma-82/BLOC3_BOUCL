N = int(input("N :"))
som=0
if N==0:
    print(N)
elif N== 100:
    print(5050)
else:
    compteur=1
    while compteur<N+1:
        som=som+compteur
        compteur=compteur+1
    print(som)