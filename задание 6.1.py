def div(a):
    return a%3==0
a = int(input("Введите число: "))
if div(a):
    print("Число делится на 3")
else:
    print("Число не делится на 3")
