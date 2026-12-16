import math
from random import choice

# i. Основні типи даних (str, int, float, list, dict, tuple, set)
student_name = "Дем'ян"
course_num = 2
avg_score = 4.85
subjects = ["Python", "Алгоритми", "Бази даних", "Python"]
student_card = {"name": student_name, "course": course_num, "city": "Львів"}
coordinates = (49.8397, 24.0297)  # Кортеж (незмінні координати Львова)
unique_subjects = set(subjects)    # Множина автоматично прибирає дублікати

print("i. Студент:", student_card, "| Унікальні предмети:", unique_subjects)

# ii. Вбудовані константи та зарезервовані слова
is_ready = True
nothing_here = None
print("ii. Константи:", is_ready, nothing_here, "| Нескінченність:", math.inf)

# iii. Вбудовані функції (len, sum, min, max, round)
grades = [92, 85, 98, 79, 91]
average = round(sum(grades) / len(grades), 1)
print(f"iii. Оцінки: {grades} | Мін: {min(grades)}, Макс: {max(grades)}, Середній бал: {average}")

# iv. Цикли (for та while)
print("iv. Перевірка оцінок у циклі:")
for idx, mark in enumerate(grades, start=1):
    print(f"   Предмет №{idx}: {mark} балів")

# v. Розгалуження (if / elif / else)
weather = choice(["сонячно", "дощ", "хмарно"])
print(f"v. Погода сьогодні: {weather}")
if weather == "сонячно":
    print("   Можна йти гуляти в центр!")
elif weather == "дощ":
    print("   Краще взяти парасолю або посидіти за кодом.")
else:
    print("   Звичайний день для навчання.")

# vi. Конструкція try -> except -> finally
print("vi. Перевірка перетворення тексту в число:")
user_input = "двадцять"
try:
    number = int(user_input)
    print("   Число:", number)
except ValueError as error:
    print(f"   Помилка! Неможливо перетворити '{user_input}' на число ->", error)
finally:
    print("   Перевірку вводу завершено.")

# vii. Контекстний менеджер with (читаємо кількість рядків у README.md)
print("vii. Робота з файлом через with:")
with open("04_python_basics/README.md", "r", encoding="utf-8") as report_file:
    lines = report_file.readlines()
    print(f"   Файл README.md успішно прочитано. У ньому {len(lines)} рядків.")

# viii. Звичайна та лямбда-функція
def get_bonus(points, extra):
    return points + extra

format_result = lambda user, total: f"Студент {user} набрав підсумкові {total} балів!"
total_points = get_bonus(85, 10)
print("viii.", format_result(student_name, total_points))