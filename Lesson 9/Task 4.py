"""
Task 4: написать программу, которая заменяет запрещенные слова из файла в звездочки
"""

import re

# читаем стоп-слова
with open("stop_words.txt", "r") as f:
    stop_words = f.read().split()

# читаем текст
with open("text.txt", "r") as f:
    content = f.read()

# заменяем каждое запрещенное слово
for word in stop_words:
    # убираем зависимость от регистра
    pattern = re.compile(re.escape(word), re.IGNORECASE)
    content = pattern.sub(lambda x: "*" * len(x.group()), content)

print(content())