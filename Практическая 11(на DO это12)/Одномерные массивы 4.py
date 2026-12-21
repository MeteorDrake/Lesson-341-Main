#Константы
marks = [5, 4, 3, 5, 2, 5, 4, 3, 5, 5]
fives_count = 0
twos_count = 0
print(f"Полный список оценок: {marks}")

#Главный цикл
for mark in marks:
    if mark == 5:
        fives_count += 1
    elif mark == 2:
        twos_count += 1

#Вывод
print(f"Количество пятерочек: {fives_count}")
print(f"Количество двоечек: {twos_count}")