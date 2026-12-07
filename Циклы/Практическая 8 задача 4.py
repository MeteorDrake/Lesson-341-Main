#Запрос m организмов
current_population_m = float(input("Введите стартовое количество организмов (m): "))

#Запрос p процентов
daily_growth_percent_p = float(input("Введите среднесуточное увеличение в процентах (p): "))

#Запрос n дней
total_days_n = int(input("Введите количество дней для размножения (n): "))

#Коэффициэнт ежедневного роста
growth_multiplier = 1 + daily_growth_percent_p / 100

#Перебор дней (ВКЛЮЧИТЕЛЬНО), нууу и по мелочи вычисления популяции к дню
for day_number in range(1, total_days_n + 1):
    print(day_number, int(current_population_m))
    current_population_m *= growth_multiplier
