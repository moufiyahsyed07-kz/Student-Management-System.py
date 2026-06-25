students = {}

def add_student():
    roll_no = input("Enter Roll Number: ")

    if roll_no in students:
        print("Student already exists!")
        return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    department = input("Enter Department: ")

    students[roll_no] = {
        "Name": name,
        "Age": age,
        "Department": department
    }

    print("Student added successfully!")

def view_students():
    if not students:
        print("No students found.")
        return

    print("\nStudent Records:")
    for roll_no, details in students.items():
        print(f"\nRoll No: {roll_no}")
        print(f"Name: {details['Name']}")
        print(f"Age: {details['Age']}")
        print(f"Department: {details['Department']}")

def search_student():
    roll_no = input("Enter Roll Number to search: ")

    if roll_no in students:
        details = students[roll_no]
        print("\nStudent Found:")
        print(f"Name: {details['Name']}")
        print(f"Age: {details['Age']}")
        print(f"Department: {details['Department']}")
    else:
        print("Student not found.")

def delete_student():
    roll_no = input("Enter Roll Number to delete: ")

    if roll_no in students:
        del students[roll_no]
        print("Student deleted successfully!")
    else:
        print("Student not found.")

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")