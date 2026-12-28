#Ввод ip адреса
ip_input = input("Введите любой IP-адрес (4 целых неотрицательных числа через точку): ")

#Разбор айпи адреса по кускам
octets = ip_input.split(".")

#Проверка каждой части айпишника
if len(octets) == 4 and all(part.isdigit() and 0 <= int(part) <= 255 for part in octets):
    print("ДА")
    print("IP-адрес корректен")
else:
    print("НЕТ")
    print("IP-адрес некорректен")