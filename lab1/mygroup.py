# Список студентов группы
groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Мария",
        "surname": "Соколова",
        "exams": ["Физика", "АиГ", "КТП"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Дмитрий",
        "surname": "Волков",
        "exams": ["Химия", "ЭЭиС", "Web"],
        "marks": [3, 4, 4]
    }
]

# Функция для вывода списка всех студентов в виде таблицы
def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), student["surname"].ljust(10), str(student["exams"]).ljust(30), str(student["marks"]).ljust(20))

# Функция для фильтрации студентов по средней оценке
def filter_students_by_average(students, average_threshold):
    filtered_students = []
    for student in students:
        avg_mark = sum(student["marks"]) / len(student["marks"])
        if avg_mark >= average_threshold:
            filtered_students.append(student)
    return filtered_students

# Запрос порогового значения от пользователя
try:
    input_average = float(input("Введите пороговое значение среднего балла для фильтрации: "))
    filtered_list = filter_students_by_average(groupmates, input_average)
    if filtered_list:
        print("\nСтуденты со средним баллом выше", input_average, ":")
        print_students(filtered_list)
    else:
        print(f"\nНет студентов со средним баллом выше {input_average}.")
except ValueError:
    print("Ошибка: введено некорректное число.")