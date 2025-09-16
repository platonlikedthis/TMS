"""
Task 1: работа с модулем os
"""

import os
print("Your OS: ", os.name) # вывод имя вашей ОС
print("Current directory: ", os.getcwd()) # вывести путь до папки, в которой вы находитесь
print(f'test_dir exists: {os.path.exists("test_dir")}')

# не понял как рассортировать файлы по расширениям :/