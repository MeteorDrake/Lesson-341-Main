import random

#Генерация списка абсолюнтно рандомно и непредсказуемо(возможно)
random_numbers = [random.randint(1, 100) for _ in range(5)]
print(f"Исходный список: {random_numbers}")

#Поиск минимального элемента
min_value = min(random_numbers)
min_index = 0

for i in range(len(random_numbers)):
    if random_numbers[i] == min_value:
        min_index = i
        break

#Замена первого элементак
random_numbers[0], random_numbers[min_index] = random_numbers[min_index], random_numbers[0]

#Вывод
print(f"Конечный список: {random_numbers}")