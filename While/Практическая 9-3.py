#Ввод
remaining_amount = int(input("Введите цену за услугу ведьмака (натуральное число): "))

#Минимальное количество монет(константа)
coins_count = 0

#Основной цикл и мутарный расчет монеток
while remaining_amount > 0:
    if remaining_amount >= 25:
        coins_count += remaining_amount // 25
        remaining_amount %= 25
    elif remaining_amount >= 10:
        coins_count += remaining_amount // 10
        remaining_amount %= 10
    elif remaining_amount >= 5:
        coins_count += remaining_amount // 5
        remaining_amount %= 5
    else:
        coins_count += remaining_amount
        remaining_amount = 0

#Вывод
print(f"Минимальное количество чеканых монет для оплаты: {coins_count}")