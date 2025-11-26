groupmates = [
{
 "name": "Александр",
 "surname": "Новиков",
 "exams": ["Информатика", "ЭЭиС", "Web"],
 "marks": [4, 3, 5]
 },
{
 "name": "Макс",
 "surname": "Сумкин",
 "exams": ["История", "АиГ", "КТП"],
 "marks": [4, 4, 4]
 },
{
 "name": "Ярик",
 "surname": "Смирнов",
 "exams": ["Философия", "ИС", "КТП"],
 "marks": [5, 5, 5]
 }

]

def print_students(students):
     print(u"Имя".ljust(15), u"Фамилия".ljust(10),
  u"Экзамены".ljust(30), u"Оценки".ljust(20))
     for student in students:
         print(student["name"].ljust(15),
  student["surname"].ljust(10), str(student["exams"]).ljust(30),
  str(student["marks"]).ljust(20))
print("Все студенты:")
print_students(groupmates)
print()
min_avg = float(input("Введите минимальный средний балл: "))
good_students = []
for student in groupmates:
    average = sum(student["marks"]) / len(student["marks"])
    if average > min_avg:
        good_students.append(student)
print(f"\nСтуденты со средним баллом выше {min_avg}:")
if good_students:
    print_students(good_students)
else:
    print("Нет таких студентов")