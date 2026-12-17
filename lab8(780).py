with open("input2.txt", "r", encoding="utf-8") as f:
    text = f.read()

#split() ділить текст на слова за будь-якою кількістю пробілів і переходів на новий рядок
words = text.split()

#set залишає лише унікальні слова, len() рахує їх кількість
print(len(set(words)))
