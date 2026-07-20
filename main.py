students=[]

def menu():
    print("====== STUDENT RECORD MANAGER ======")

    print("1. View Students")
    print("2. Add Student")
    print("3. Remove Student")
    print("4. Search Student")
    print("5. Save Students")
    print("6. Exit")

def view_students():
    if not students:
        print("student information not available")
    else:
        for i , student in enumerate(students):
            print(f"student {i+1}")
            for key,value in student.items():
                print(f"{key} : {value}")
            print()
def add_student():
    try:
        new_name=input("Enter your name: ").strip()
        if not new_name:
            print("Name cannot be empty")
            return
        new_age= int(input("Enter your age: "))
        course = input("Enter your course").strip()
        if not course:
            print("course is empty")
            return 
        if new_name.lower() in [student["Name"].lower() for student in students]:
            print("Student already in the record")
            student={
                "Name" :new_name,
                "Age" : new_age,
                "Course" : course
            }
            students.append(student)
            print("Student information added successfully")
        else:
            print("Invalid information")
    except ValueError:
        print("Invalid information")

def remove_student():
    if not students :
        print("no student to remove")
        return
    try:
        del_student=int(input("Enter student number: "))
        if del_student < 1 or del_student > len(students):
            print("Invalid student number")
        else:
            students.pop(del_student-1)
            print("Student deleted successfully")
    except ValueError:
        print("Invalid student number")
def search():
    search_student = input("Enter a name: ")
    found = False
    for student in students:
        if search_student.lower() == student["Name"].lower():
            print("Student found \n")
            for key , value in student.items():
                print(f"{key} : {value}")
            found = True
            break
    if not found:
        print("Student not found")
def save():
    with open("Student_management.txt", "w") as file :
        for student in students:
            file.write("====================\n")
            file.write(f"Name : {student['Name']}\n")
            file.write(f"Age : {student['Age']}\n\n")
            file.write(f"Course: {student['Course']}\n\n")

while True:
    menu()
    try:

        choose = int(input("Enter a number: "))
        if choose==1:
            view_students()
        elif choose == 2:
            add_student()
        elif choose==3:
            remove_student()
        elif choose == 4:
            search()
        elif choose == 5:
            save()
        elif choose == 6:
            print("Goodbye !")
            break
    except ValueError:
        print("Invalid number")
