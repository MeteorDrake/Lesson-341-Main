#Константы из условия задачи
alphabet = ['X', 'Y', 'Z']
word_length = 5
target_position = 179

#Все возможные последовательности в алфавитном порядке
all_sequences = []
for a1 in alphabet:
    for a2 in alphabet:
        for a3 in alphabet:
            for a4 in alphabet:
                for a5 in alphabet:
                    all_sequences.append((a1, a2, a3, a4, a5))

#По скольку нумирация почти во всех популярных языках программированния начинается с 0, вычтаем из переменной еденицу
result_word = "".join(all_sequences[target_position - 1])

#Вывод
print(f"Машине под номером {target_position} досталось имя: {result_word}")