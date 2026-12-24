# Исходная строка с ценами товаров из условия
prices_str = '100 50 200 150 75 300'

# 1–2. Разбиваем строку по пробелам (split) и преобразуем элементы в числа (int)
prices = [int(price) for price in prices_str.split()]

# Находим самую высокую цену до её удаления из списка
max_price = max(prices)

# 3. Удаляем самый дорогой товар (300)
prices.remove(max_price)

# 4. Добавляем новый товар со скидкой 50% от максимума (используем // для сохранения целого числа, если делится нацело)
discounted_price = max_price // 2 if max_price % 2 == 0 else max_price * 0.5
prices.append(discounted_price)

# 5. Сортируем список цен от меньшего к большему
prices.sort()

# 6. Выводим все цены через запятую
print("Цены товаров:", end=" ")
print(*prices, sep=", ")

# 7. Выводим среднюю цену
average_price = sum(prices) / len(prices)
print(f"Средняя цена: {average_price}")
