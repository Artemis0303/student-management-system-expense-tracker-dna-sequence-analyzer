# student_management.py

students = []

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")

        student = {"name": name, "roll": roll}
        students.append(student)

        print("Student added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No students found.")
        else:
            for student in students:
                print(f"Name: {student['name']}, Roll: {student['roll']}")

    elif choice == "3":
        roll = input("Enter roll number to search: ")

        found = False
        for student in students:
            if student["roll"] == roll:
                print(f"Found: {student}")
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "4":
        roll = input("Enter roll number to delete: ")

        for student in students:
            if student["roll"] == roll:
                students.remove(student)
                print("Student deleted.")
                break
        else:
            print("Student not found.")

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")

