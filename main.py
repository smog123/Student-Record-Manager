students={}

def menu():
    print("====== STUDENT RECORD MANAGER ======")

    print("1. View Students")
    print("2. Add Student")
    print("3. Remove Student")
    print("4. Search Student")
    print("5. Save Students")
    print("6. Exit")

def view_student():
    if not students:
        print("No student record yet")
    else:
        for key,value in students.items():
            print(f"{key}: {value}")
        print()
def add_student():
    try:
        new_name=input("Enter student name: ")
        new_age=int(input("Enter Sstudentage: "))
        new_course= input("Enter new course: ")
    pass
def search_student():
    pass
def save():
    pass

