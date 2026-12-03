#Ввод
target_number = int(input("Введите целое число (0 или больше) для вычисления факториала: "))

#Фактариал 0 и 1
factorial_result = 1

#Перемножение
for multiplier in range(1, target_number + 1):
    factorial_result *= multiplier

#Вывод
print(f"Факториал числа {target_number} равен: {factorial_result}")