#Запрос нат чисел
range_start = int(input("Введите начальное натуральное число (m): "))
range_end = int(input("Введите конечное натуральное число (n, не меньше m): "))

#Перебирание
for number in range(range_start, range_end + 1):
    # Проверяем выполнение хотя бы 1 условия
    is_multiple_of_17 = (number % 17 == 0)
    ends_with_9 = (number % 10 == 9)
    is_multiple_of_3_and_5 = (number % 3 == 0 and number % 5 == 0)

    if is_multiple_of_17 or ends_with_9 or is_multiple_of_3_and_5:
        print(number)
