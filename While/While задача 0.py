import random

secret_number = random.randint(1, 100)

#Константы
attempts_count = 0
user_guess = 0

while user_guess != secret_number:
    user_guess = int(input("Введите ваше число (от 1 до 100): "))
    attempts_count += 1
    if user_guess > secret_number:
        print("Ваше число больше загаданного.")
    elif user_guess < secret_number:
        print("Ваше число меньше загаданного.")

#Вывод
print(f"Поздравляю! Вы угадали число {secret_number} за {attempts_count} попыток.")
