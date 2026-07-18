# # CRUD OPERATIONS IN GRADE MANAGEMENT SYSYTEM

# # CREATING A DICT
# student = {
#     'ankit': 85,
#     'rana': 90
# }

# print(student['ankit'])
# print(student['rana'])

student_grades = {}

def add_student(name, grade):
    student_grades[name] = grade

    print(f"added {name} with grade {grade}")

def update_student(name,grade):
    if name in student_grades:
        student_grades[name] = grade
        print(f"updated {name} with the {grade}")

    else:
        print(f"{name} is not found")

def delete_student(name):
    if name in student_grades:
        del student_grades[name]
        print(f"{name} has been deleted")
    else:
        print(f"{name} is not found")

# view data 
def display_students():
    if student_grades:
        for name, grade in student_grades.items():
            print(f"{name} : {grade}")
    else:
        print(" no student found/added")


def main():
    while True:
        print('\n student management system')
        print('1. add student')
        print('2. update student')
        print('3. delete student')
        print('4. display students')
        print('5. exit')

        choice = input('enter your choice: ')

        if choice == '1':
            name = input('enter student name: ')
            grade = float(input('enter student grade: '))
            add_student(name, grade)

        elif choice == '2':
            name = input('enter student name: ')
            grade = float(input('enter new grade: '))
            update_student(name, grade)

        elif choice == '3':
            name = input('enter student name: ')
            delete_student(name)

        elif choice == '4':
            display_students()

        elif choice == '5':
            print('exiting...')
            break

        else:
            print('invalid choice. please try again.')


if __name__ == "__main__":
    main()