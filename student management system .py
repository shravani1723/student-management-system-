# Student Management System

students = {}

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":
        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        marks = float(input("Enter Marks: "))

        students[roll] = {
            "Name": name,
            "Marks": marks
        }

        print("Student Added Successfully!")

    # View Students
    elif choice == "2":
        if not students:
            print("No Student Records Found!")
        else:
            print("\n===== STUDENT RECORDS =====")

            for roll, data in students.items():
                print("Roll Number:", roll)
                print("Name:", data["Name"])
                print("Marks:", data["Marks"])
                print("-" * 30)

    # Search Student
    elif choice == "3":
        roll = input("Enter Roll Number to Search: ")

        if roll in students:
            print("\nStudent Found!")
            print("Roll Number:", roll)
            print("Name:", students[roll]["Name"])
            print("Marks:", students[roll]["Marks"])
        else:
            print("Student Not Found!")

    # Delete Student
    elif choice == "4":
        roll = input("Enter Roll Number to Delete: ")

        if roll in students:
            del students[roll]
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found!")

    # Exit
    elif choice == "5":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid Choice! Please try again.")