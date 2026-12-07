#Общее кол-во чисел для проверочки
total_numbers = 10
is_all_even = True

#Цикл для поочередного ввода 10чисел
for number_index in range(1, total_numbers + 1):
    current_number = int(input(f"Введите {number_index} целое число из {total_numbers} заданных: "))

    #Проверка логического остатка
    if current_number % 2 != 0:
        is_all_even = False

#Итоговая проверка правильности
if is_all_even:
    print("YES")
else:
    print("NO")