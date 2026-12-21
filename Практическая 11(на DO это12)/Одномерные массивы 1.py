#Ввод
max_number = int(input("Введите натуральное число (Оно должно быль больше 0): "))

#Создание списочка
odd_numbers = [num for num in range(1, max_number + 1, 2)]

#Вывод
print(f"Список нечётных чисел от 1 до {max_number}: {odd_numbers}")