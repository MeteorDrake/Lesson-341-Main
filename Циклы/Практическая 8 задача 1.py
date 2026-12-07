#Ввод
base_number = int(input("Введите любое натуральное число для таблицы умножения: "))

#Составление таблицы умножения
for multiplier in range(1, 11):
    product = base_number * multiplier
    print(f"{base_number} x {multiplier} = {product}")