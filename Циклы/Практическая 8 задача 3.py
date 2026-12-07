#Ввод
upper_limit = int(input("Введите любое натуральное число для вычисления знакочередующейся суммы: "))

alternating_sum = 0

#Запуск цикла и основные расчеты
for current_number in range(1, upper_limit + 1):
    if current_number % 2 != 0:
        alternating_sum += current_number
    else:
        alternating_sum -= current_number

#Вывод
print(alternating_sum)