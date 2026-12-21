#вВОД
word = input("Введите слово для проверки на палиндром: ").strip().lower()

#Конвертирование строки в символы
chars_list = list(word)

#Создание злой копии с альтернативной вселенной
reversed_chars = chars_list[::-1]

#Сравнение списков
if chars_list == reversed_chars:
    print("Это палиндром")
else:
    print("Не палиндром")