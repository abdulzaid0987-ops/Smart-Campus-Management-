# STUDENT MANAGEMENT SYSTEM

students = {}

subjects = ["Calculus", "Basics of Electronics",
            "Engineering Physics"]


# 1. Add Student Details
def student_details():
    roll = input("Enter Roll Number: ")

    if roll in students:
        print("Student Already Exists!")
    else:
        name = input("Enter Student Name: ")
        department = input("Enter Department: ")

        students[roll] = {
            "name": name,
            "department": department,
            "minor1": {},
            "minor2": {}
        }

        print("Student Details Added Successfully!")

# 2. View Student Details
def view_student():
    roll = input("Enter Roll Number: ")

    if roll in students:
        print("\n--- STUDENT DETAILS ---")
        print("Roll Number:", roll)
        print("Name:", students[roll]["name"])
        print("Department:", students[roll]["department"])

        # Minor 1 and Minor 2 Marks
        for minor in ["minor1", "minor2"]:
            print("\n---", minor.upper(), "MARKS ---")

            if students[roll][minor]:
                for subject in subjects:
                    if subject in students[roll][minor]:
                        marks = students[roll][minor][subject]
                        print(subject, ":", marks, "/ 40")

                        if marks >= 16:
                            print("Status: Pass")
                        else:
                            print("Status: Fail")
            else:
                print("Marks Not Entered Yet!")

        # Attendance Details
        print("\n--- ATTENDANCE DETAILS ---")

        if "attendance" in students[roll]:
            for subject in subjects:
                percentage = students[roll]["attendance"][subject]

                print("\n", subject)
                print("Attendance:", round(percentage, 2), "%")

                if percentage >= 75:
                    print("Status: Eligible")
                else:
                    print("Status: Shortage")
        else:
            print("Attendance Not Entered Yet!")

    else:
        print("Student Not Found!")


# 3. Marks Calculator
def marks_calculator():
    roll = input("Enter Roll Number: ")

    if roll in students:
        print("Student:", students[roll]["name"])

        print("\n1. Minor 1")
        print("2. Minor 2")

        choice = input("Select Minor: ")

        if choice == "1":
            minor = "minor1"
        elif choice == "2":
            minor = "minor2"
        else:
            print("Invalid Choice!")
            return

        print("\n---", minor.upper(), "MARKS ---")

        marks_data = {}

        for subject in subjects:
            marks = int(input("Enter " + subject + " Marks (out of 40): "))

            if marks < 0 or marks > 40:
                print("Invalid Marks!")
                return

            marks_data[subject] = marks

            if marks >= 16:
                print("Pass")
            else:
                print("Fail")

        students[roll][minor] = marks_data

        print("\nMarks Saved Successfully!")

    else:
        print("Student Not Found!")

# 4. Attendance Manager
def attendance_manager():
    roll = input("Enter Roll Number: ")

    if roll in students:
        print("Student:", students[roll]["name"])

        attendance = {}

        for subject in subjects:
            print("\n---", subject, "---")

            total = int(input("Enter Total Classes: "))
            attended = int(input("Enter Attended Classes: "))

            if total > 0 and attended >= 0 and attended <= total:
                percentage = (attended / total) * 100

                attendance[subject] = percentage

                print("Attendance:", round(percentage, 2), "%")

                if percentage >= 75:
                    print("Status: Eligible")
                else:
                    print("Status: Shortage")
            else:
                print("Invalid Class Details!")
                return

        students[roll]["attendance"] = attendance

        print("\nAttendance Saved Successfully!")

    else:
        print("Student Not Found!")


# Main Menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student Details")
    print("2. View Student Details")
    print("3. Marks Calculator")
    print("4. Attendance Manager")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        student_details()

    elif choice == "2":
        view_student()

    elif choice == "3":
        marks_calculator()

    elif choice == "4":
        attendance_manager()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")
            
