import random

#Генерация случайного числа от 1 до 10
secret_number = random.randint(1, 10)

#Макс. кол-во попыток после которых пользователь проигрывает
max_attempts = 3

#Цикл для отсчета попыток
for attempt_number in range(1, max_attempts + 1):
    #Запрос на ввод правильного для задачи числа
    user_guess = int(input(f"Попытка {attempt_number} из {max_attempts}. Введите целое число от 1 до 10: "))

    # Проверка совпадений
    if user_guess == secret_number:
        print("Поздравляем, вы выиграли")
        break
    elif user_guess < secret_number:
        print("К сожалению загаданное число больше вашего. Попробуйте лучше.")
    else:
        print("К сожалению загаданное число меньше вашего. Попробуйте лучше.")
else:
    print(f"Попытки кончились, вы проиграли. Было загадано богом рандома число {secret_number}.")