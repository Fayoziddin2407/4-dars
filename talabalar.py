talabalar=[("Ali", 85),("Vali", 92),("Aziza", 78)]

jami=0
eng_yuqori_ball=0
eng_yuqori_ism=""

for ism, ball in talabalar:
    print(f"{ism}: {ball}")
    jami+=ball
    if ball>eng_yuqori_ball:
        eng_yuqori_ball=ball
        eng_yuqori_ism=ism

print("Eng yuqori ball egasi:", eng_yuqori_ism, "-", eng_yuqori_ball)
print("O'rtacha ball:", jami/len(talabalar))