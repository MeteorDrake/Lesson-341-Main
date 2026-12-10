#Флажок и инициализация переменной
is_after_alexandra = False
people_between = 0

print("Вводите имена участников очереди (каждое на новой строке):")

#Бексконечный цикл
while True:
    participant_name = input("Имя участника: ")
    if participant_name == "Левон":
        break
    if is_after_alexandra:
        people_between += 1
    elif participant_name == "Александра":
        is_after_alexandra = True

#Вывод
print(f"Максимальное количество людей в очереди между Александрой и Левоном: {people_between}")