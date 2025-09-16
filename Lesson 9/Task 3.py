"""
Task 3:  Напишите программу, которая считывает текст из файла (в файле может быть больше одной строки) и выводит
в новый файл самое часто встречаемое слово в каждой строке и число – счётчик количества повторений этого слова в строке.
"""

import re
with open("test_file2.txt", "r") as f: # читаем файл
    content = f.read().lower()   # читаем всё и переводим в нижний регистр

# находим все последовательности из букв, цифр и подчёркиваний
words = re.findall(r"\w+", content)

# считаем слова
word_counts = {}
for word in words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

# находим самое частое слово
most_common_word = None
max_count = 0
for word, count in word_counts.items():
    if count > max_count:
        most_common_word = word
        max_count = count

print(f"Самое частое слово: '{most_common_word}', встретилось в тексте {max_count} раза.")
