def div(a):
    return 100 / a
try:
    a = float(input("Введите число: "))
    if a == 0:
        print("Деление на ноль невозможно.")
    else:
        print(f"100 / {a} = {div(a)}")
except ValueError:
    print("Введено не число. Пожалуйста, введите число.")