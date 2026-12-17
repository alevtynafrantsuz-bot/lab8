from datetime import datetime

d1 = input("Введіть першу дату:")
d2 = input("Введіть другу дату:")

date1 = datetime.strptime(d1, "%Y-%m-%d")
date2 = datetime.strptime(d2, "%Y-%m-%d")

print("Кількість днів:", abs((date2 - date1).days))
