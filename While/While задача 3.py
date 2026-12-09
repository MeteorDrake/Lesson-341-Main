#Заданая переменная
fives_count = 0

#Главный цикл(бесконечный)
while True:
    grade = int(input("Введите оценку от 1 до 5 (или число <= 0 / > 5 для завершения): "))
    if not (1 <= grade <= 5):
        break
    if grade == 5:
        fives_count += 1

#Вывод
print(f"Количество пятёрок: {fives_count}")
