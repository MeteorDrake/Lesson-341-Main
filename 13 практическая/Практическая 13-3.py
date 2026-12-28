#Запрос полного пути к файлу
file_path = input("Введите полный путь к файлу в Windows из современных ревизий (например, C:\\Windows\\System32\\calc.exe): ")

#Разбор строки
path_parts = file_path.split("\\")

#Вывод каждой части по отдельности
print("\n".join(path_parts))