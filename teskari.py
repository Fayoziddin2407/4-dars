n=int(input("Nechta son kiritasiz: "))
sonlar=[]

for i in range(n):
    sonlar.append(int(input(f"{i+1}-son: ")))

print("Teskari tartibda:", sonlar[::-1])
print("O'sish tartibida:", sorted(sonlar))
print("Kamayish tartibida:", sorted(sonlar, reverse=True))