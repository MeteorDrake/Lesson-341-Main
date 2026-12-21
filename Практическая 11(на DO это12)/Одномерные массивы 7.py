#Константа
numbers = [10, 20, 30, 40, 50]

#Ввод
target_number = int(input("Введите число для поиска в списке (например 10): "))

#Перебивка индексов начиная с 0
for i in range(len(numbers)):
    if numbers[i] == target_number:
        print(f"Индекс найденного числа: {i}")
        break
else:
    print("Да нет такого числа!")