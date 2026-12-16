#Константы и переменные
max_val = 150
fifth_powers = [i ** 5 for i in range(max_val + 1)]
powers_set = set(fifth_powers[1:])
found = False

#Переборчик и основные циклы с очень страшными расчетами и долгой обработкой вычислений того, чтобы числа подходили условию еще более страшной задачке
for a in range(1, max_val + 1):
    for b in range(a, max_val + 1):
        for c in range(b, max_val + 1):
            for d in range(c, max_val + 1):
                sum_four = (fifth_powers[a] + fifth_powers[b] + fifth_powers[c] + fifth_powers[d])
                if sum_four in powers_set:
                    e = round(sum_four ** 0.2)
                    print(f"Найденные числа: a={a}, b={b}, c={c}, d={d}, e={e}")
                    print(f"Сумма a + b + c + d + e = {a + b + c + d + e}")
                    found = True
                    break
            if found:
                break
        if found:
            break
    if found:
        break