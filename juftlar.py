n=int(input("nechta son kiritasiz: "))
sonlar=[]
juftlar=[]

for i in range(n):
    son=int(input(f"{i+1}-son: "))
    sonlar.append(son)
    if son%2==0:
        juftlar.append(son)

print("Juftlar:", juftlar)
print("Juftlar soni:", len(juftlar))

if juftlar:
    print("Juftlar o'rtachasi:", sum(juftlar)/len(juftlar))
else:
    print("Juft son kiritilmadi")