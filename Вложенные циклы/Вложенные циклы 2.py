#Ввод
number = int(input("Введите натуральное число для поиска его цифрового корня: "))

#Основной цикл
while number >= 10:
    digits_sum = 0
    while number > 0:
        digits_sum += number % 10
        number //= 10
    number = digits_sum

#Вывод
print(f"Цифровой корень числа это {number}")