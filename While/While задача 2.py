#Запуск цикла
while True:
    current_number = int(input("Введите целое число, делящееся на 7 (или любое другое для завершения): "))
    if current_number % 7 != 0:
        break
        
    #Вывод
    print(current_number)
