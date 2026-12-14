#Ввод и инициализация флажков
start_num = int(input("Введите начальное натуральное число: "))
end_num = int(input("Введите конечное натуральное число, что больше предыдущего: "))
found_primes = True
is_prime = True

#Проверка диапозона
if start_num >= end_num:
    print("Ошибка: второе число должно быть строго больше первого")
else:
    found_primes = False

    #Переборка диапозонов
    for current_num in range(start_num, end_num + 1):
        if current_num < 2:
            continue
        for divisor in range(2, int(current_num ** 0.5) + 1):
            if current_num % divisor == 0:
                is_prime = False
                break

        #Переключение флажка
        if is_prime:
            print(current_num)
            found_primes = True

    #Если ничего не нашлось
    if not found_primes:
        print("В заданном диапазоне простых чисел нет.")
