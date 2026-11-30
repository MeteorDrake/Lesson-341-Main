#Основная константа данная из условия задачи
hours_in_day = 24

#Всего сутки разделены на 5 частей, но прошла только 1 часть (1/5)
total_parts = 5
passed_parts = 1

#Вычисление количество прошедших часов и перевод 1/5 в часы путем деления
passed_hours = (hours_in_day / total_parts) * passed_parts

#Переводим дробную часть часов в минуты для корректного ответа
hours = int(passed_hours)
minutes = round((passed_hours - hours) * 60)

print(f"Сейчас {hours:02d}:{minutes:02d}")
