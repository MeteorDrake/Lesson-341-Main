#Перехват ошибки
try:
    #Ввод
    raw_num1 = input("Введите первое целое число (например, 5): ")
    raw_num2 = input("Введите второе целое число (например, 10): ")

    #Преобразование строки в число
    num1 = int(raw_num1)
    num2 = int(raw_num2)

    #Сложение
    numbers_sum = num1 + num2
    print(f"Сумма чисел: {numbers_sum}")

except ValueError:
    #Ошибка
    print("Вводи цифры пожалуйста")