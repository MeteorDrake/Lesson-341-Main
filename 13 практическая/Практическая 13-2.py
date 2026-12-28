#Ввод
strings_count = int(input("Введите натуральное число, которое определит количество элементов в массиве: "))

#Создание пустого списка
all_characters = []

#Основной цикл с вводом элементов массива и енр создания
for i in range(strings_count):
    current_string = input(f"Введите строку №{i + 1}: ")
    all_characters.extend(current_string)

#Вывод
print(f"Ваш массив готов: {all_characters}")