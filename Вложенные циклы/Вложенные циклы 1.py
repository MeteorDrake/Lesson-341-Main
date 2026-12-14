#Размер дски
size = 8

#Главный цикл с вложенным
for row in range(size):
    for col in range(size):
        if (row + col) % 2 == 0:
            print("W", end=" ")
        else:
            print("B", end=" ")
    print()