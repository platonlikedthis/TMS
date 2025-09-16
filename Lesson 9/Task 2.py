"""
Task 2: Замена имен ФИО на N в судебной решении в текстовом файле
"""

old_text = "Эверт-Колокольцева Елизавета Александровна"
new_text = "N"

with open("test_file.txt", "r") as f: # читаем файл
    content = f.read()
content = content.replace(old_text, new_text) # заменяем
with open("test_file.txt", "w") as f: # перезаписываем файл
    f.write(content)
with open("test_file.txt", "r") as f: # читаем и выводим новый результат
    print("Результат: \n", f.read())