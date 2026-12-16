#Списочек
my_list = [1, 2, 3]
print("Исходный список:", my_list)

my_list[0] = 100
print("Изменённый список:", my_list)

#Картеж
my_tuple = (1, 2, 3)
print("\nИсходный кортеж:", my_tuple)

try:
    my_tuple[0] = 100
except TypeError as error:
    print("Ошибка при изменении кортежа:", error)

#Строчка
my_string = "cat"
print("\nИсходная строка:", my_string)

try:
    my_string[0] = "b"
except TypeError as error:
    print("Ошибка при изменении строки:", error)