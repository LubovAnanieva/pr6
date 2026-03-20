def lucky(ticket):
    length = len(ticket)
    if length % 2 != 0:
        return False

    half = length // 2
    first_half = ticket[:half]
    second_half = ticket[half:]

    sum_first = sum(int(d) for d in first_half)
    sum_second = sum(int(d) for d in second_half)

    return sum_first == sum_second

ticket = input("Введите номер билета: ")

if lucky(ticket):
    print("Билет счастливый!")
else:
    print("Обычный билет")