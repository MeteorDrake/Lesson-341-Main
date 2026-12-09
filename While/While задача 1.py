#Константы
STOP_WORDS = {"стоп", "хватит", "достаточно"}
words_count = 0

#Основной цикл
while True:
    current_word = input("Введите слово (или 'стоп', 'хватит', 'достаточно' для завершения): ")
    if current_word in STOP_WORDS:
        break
    words_count += 1

#Вывод
print(f"Общее количество слов: {words_count}")
