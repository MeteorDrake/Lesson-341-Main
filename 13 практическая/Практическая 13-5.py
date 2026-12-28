#Ввод
raw_numbers = input("Введите целые числа через пробел: ")
numbers_list = [int(num) for num in raw_numbers.split()]

#Инициализация переменной
pairs_count = 0

#Проход по каждому уникальному числу в списке
for unique_num in set(numbers_list):
    occurrences = numbers_list.count(unique_num)
    if occurrences > 1:
        pairs_count += occurrences * (occurrences - 1) // 2

#Вывод совпадающих пар
print(f"Количество совпадающих пар: {pairs_count}")