#Ввод
number = int(input("Введите натуральное число: "))

#Инициализация последней цифры ввода
last_digit = number % 10

#Инициализация каунтеров
count_threes = 0
count_last_digit = 0
count_even = 0
sum_greater_five = 0
product_greater_seven = 1
count_zero_or_five = 0

#Разборка числа справа на лево
while number > 0:
    current_digit = number % 10

    if current_digit == 3:
        count_threes += 1

    if current_digit == last_digit:
        count_last_digit += 1

    if current_digit % 2 == 0:
        count_even += 1

    if current_digit > 5:
        sum_greater_five += current_digit

    if current_digit > 7:
        product_greater_seven *= current_digit

    if current_digit == 0 or current_digit == 5:
        count_zero_or_five += 1
    number //= 10

#Вывод результата
print(f"Количество цифр 3: {count_threes}")
print(f"Количество вхождений последней цифры: {count_last_digit}")
print(f"Количество чётных цифр: {count_even}")
print(f"Сумма цифр, больших пяти: {sum_greater_five}")
print(f"Произведение цифр, больших семи: {product_greater_seven}")
print(f"Количество цифр 0 и 5: {count_zero_or_five}")