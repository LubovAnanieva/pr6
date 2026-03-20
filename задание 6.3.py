def magic_date(date):
    number = date.split('.')
    day = int(number[0])
    month = int(number[1])
    year_str = number[2]
    last_two = int(year_str[-2:])
    prod = day * month
    return prod == last_two
date = input("Введите дату в формате ДД.ММ.ГГГГ: ")
if magic_date(date):
    print("Дата магическая!")
else:
    print("Обычная дата.")