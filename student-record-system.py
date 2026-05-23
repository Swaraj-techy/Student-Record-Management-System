# Student Record Management System with Search Feature

students = []

# Add Student
def add_student():
    name = input("Enter student name: ")
    age = input("Enter age: ")
    subject = input("Enter subject: ")
    marks = input("Enter marks: ")

    student = {
        "Name": name,
        "Age": age,
        "Subject": subject,
        "Marks": marks
    }

    students.append(student)
    print("Student added successfully!\n")


# View Students
def view_students():
    if len(students) == 0:
        print("No student records found.\n")
    else:
        print("\nStudent Records:")
        for i, student in enumerate(students, start=1):
            print(f"\nStudent {i}")
            for key, value in student.items():
                print(f"{key}: {value}")


# Search Student
def search_student():
    name = input("Enter student name to search: ")

    for student in students:
        if student["Name"].lower() == name.lower():
            print("\nStudent Found:")
            for key, value in student.items():
                print(f"{key}: {value}")
            return

    print("Student not found!\n")


# Update Student
def update_student():
    name = input("Enter student name to update: ")

    for student in students:
        if student["Name"].lower() == name.lower():
            student["Age"] = input("Enter new age: ")
            student["Subject"] = input("Enter new subject: ")
            student["Marks"] = input("Enter new marks: ")

            print("Student record updated successfully!\n")
            return

    print("Student not found!\n")


# Delete Student
def delete_student():
    name = input("Enter student name to delete: ")

    for student in students:
        if student["Name"].lower() == name.lower():
            students.remove(student)
            print("Student deleted successfully!\n")
            return

    print("Student not found!\n")


# Main Menu
while True:
    print("===== Student Record Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.\n")