#Ввод
max_number = int(input("Введите натуральное число n: "))

#Инциализация главного счетчика
current_number = 0

#Запуск основного цикла
while current_number < max_number:
    current_number += 1

    #Пропускзапрещенных числе
    if (
        (5 <= current_number <= 9)
        or (17 <= current_number <= 37)
        or (78 <= current_number <= 87)
    ):
        continue

    #Вывод
    print(current_number)