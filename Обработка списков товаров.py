#Константа
prices_str = '100 50 200 150 75 300'

#Разбитие строки
prices = [int(price) for price in prices_str.split()]

#Самая высокая цена в списке
max_price = max(prices)

#уДАЛЕНИЕ САМОГО ДОРОГОГО ЦЕНИКА
prices.remove(max_price)

#Ввод нового товара со скидкой 50%
discounted_price = max_price // 2 if max_price % 2 == 0 else max_price * 0.5
prices.append(discounted_price)

#Сортировка от меньшего к большему
prices.sort()

#Вывод всех цен
print("Цены товаров:", end=" ")
print(*prices, sep=", ")

#Вывод средней цены
average_price = sum(prices) / len(prices)
print(f"Средняя цена: {average_price}")