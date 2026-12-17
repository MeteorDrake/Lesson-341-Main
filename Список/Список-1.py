#Списочек
prices = [100, 50, 200, 150]

#Максимальная и минимальная цена
max_price = max(prices)
min_price = min(prices)

#Средняя цена
average_price = sum(prices) / len(prices)

#Вывод всех результатов
print(f"Самая дорогая цена: {max_price}")
print(f"Самая дешёвая цена: {min_price}")
print(f"Средняя цена: {average_price}")
print("Все цены:", end=" ")
print(*prices, sep=", ")