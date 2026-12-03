#Диапазон
start_num = int(input("Введите начальное целое число (m): "))
end_num = int(input("Введите конечное целое число (n): "))

if start_num < end_num:
    for current_num in range(start_num, end_num + 1):
        print(current_num)
else:
    for current_num in range(start_num, end_num - 1, -1):
        print(current_num)