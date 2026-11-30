#Ввод
upper_limit = int(input("Введите число n(число должно быть целым положительным, к примеру 42): "))

#Количество чисел которые делятся на 2, 3 и 5
div_by_2 = upper_limit // 2
div_by_3 = upper_limit // 3
div_by_5 = upper_limit // 5

#Основные пересечения
div_by_6 = upper_limit // 6
div_by_10 = upper_limit // 10
div_by_15 = upper_limit // 15

#Числа которые делятся сразу на все три числа
div_by_30 = upper_limit // 30

#Количество чисел делящихся хотя бы на одно из них
divisible_count = (div_by_2 + div_by_3 + div_by_5) - (div_by_6 + div_by_10 + div_by_15) + div_by_30

not_divisible_count = upper_limit - divisible_count

#Вывод
print(f"Количество целых положительных чисел(не делящихся на 2, 3 и 5) в промежутке от 1 до {upper_limit}: {not_divisible_count}")