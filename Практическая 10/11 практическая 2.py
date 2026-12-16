#Константа
budget = 200

#Перебивка количества бычков
for bulls in range(budget // 20 + 1):
    #Сколько коров
    for cows in range(budget // 10 + 1):
        #сКОЛЬКО ОСТАНЕТСЯ ДЕНЕГ
        calves = budget - (20 * bulls + 10 * cows)

        #Проверка против отрицательного количества и вызова сингулярности с черной дырой
        if calves >= 0 and (bulls + cows + calves >= 1):
            print(f"Всего быков: {bulls}, всего коров: {cows}, всего телят: {calves}")