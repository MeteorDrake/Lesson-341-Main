#Константы
total_days = 365

#Перебивка по количеству дней
for months_28 in range(1, total_days // 28 + 1):
    for months_30 in range(1, total_days // 30 + 1):
        remaining_days = total_days - (28 * months_28 + 30 * months_30)

        #Проверка остатка
        if remaining_days > 0 and remaining_days % 31 == 0:
            months_31 = remaining_days // 31
            print(f"n = {months_28}, k = {months_30}, m = {months_31}")