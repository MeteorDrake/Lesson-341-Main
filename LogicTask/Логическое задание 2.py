#Запрашиваем границы диапазона в одну строку и сразу преобразуем в целые числа
start_num, end_num = map(int, input("Введите два целых положительных числа A и B через пробел: ").split())

even_sum = 0  #Сумма четных чисел
odd_sum = 0   #Сумма нечетных чисел

#Перебираем все числа от A до B включительно
for number in range(start_num, end_num + 1):
    if number % 2 == 0:
        even_sum += number
    else:
        odd_sum += number

#Вычисляем разность между суммой четных и суммой нечетных
difference = even_sum - odd_sum

#Выводим разность через f-строку
print(f"Разность между суммой четных и нечетных чисел: {difference}")