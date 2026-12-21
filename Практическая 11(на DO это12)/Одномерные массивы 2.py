#Константа цен
prices = [1500, 500, 2000, 3500, 1000, 4500]

#Вычисления
max_price = max(prices)
min_price = min(prices)
total_cost = sum(prices)
average_price = total_cost / len(prices)

#Вывод
print(f"Самый дорогой товар стоиот {max_price}")
print(f"Самый дешевый товар стоит {min_price}")
print(f"Общая стоимость всех товаров стоит {total_cost}")
print(f"Средняя цена товара стоит {average_price:.2f}")