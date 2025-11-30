# mygroup.py
# Лабораторная №1. Список студентов и фильтрация по среднему баллу.

# Список студентов: каждый студент описывается словарём.
groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5],
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4],
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5],
    },
    {
        "name": "Мария",
        "surname": "Сидорова",
        "exams": ["Информатика", "Web", "КТП"],
        "marks": [3, 4, 5],
    },
    {
        "name": "Елена",
        "surname": "Кузнецова",
        "exams": ["Философия", "История", "ИС"],
        "marks": [5, 4, 4],
    },
]

def avg_mark(student):
    """Возвращает средний балл студента."""
    return sum(student["marks"]) / len(student["marks"])

def filter_students(students, min_avg):
    """
    Возвращает новый список студентов,
    у которых средний балл >= min_avg.
    """
    result = []
    for st in students:
        if avg_mark(st) >= min_avg:
            result.append(st)
    return result

def print_students(students):
    """Печатает таблицу со студентами в красивом виде."""
    # Заголовок таблицы
    print("Имя".ljust(15),
          "Фамилия".ljust(15),
          "Экзамены".ljust(40),
          "Оценки".ljust(20),
          "Средний балл".ljust(15))

    # Строки таблицы
    for st in students:
        exams_str = ", ".join(st["exams"])
        marks_str = ", ".join(str(m) for m in st["marks"])
        avg = f"{avg_mark(st):.2f}"
        print(st["name"].ljust(15),
              st["surname"].ljust(15),
              exams_str.ljust(40),
              marks_str.ljust(20),
              avg.ljust(15))

if __name__ == "__main__":
    try:
        threshold = float(input("Введите минимальный средний балл: "))
    except ValueError:
        print("Ошибка: введите число, например 4.0")
    else:
        selected = filter_students(groupmates, threshold)
        if not selected:
            print("Нет студентов с таким средним баллом или выше.")
        else:
            print("\nСтуденты, удовлетворяющие условию:\n")
            print_students(selected)
