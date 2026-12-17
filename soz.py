gap=input("Gap kiriting: ")
sozlar=gap.split()
print("So'zlar soni:", len(sozlar))

if sozlar:
    eng_uzun=max(sozlar, key=len)
    print("Eng uzun so'z:", eng_uzun)
    print("Teskari tartibda:", " ".join(sozlar[::-1]))
else:
    print("xato!!!")