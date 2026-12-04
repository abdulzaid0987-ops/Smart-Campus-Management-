# Smart-Campus-Management-

# ==================================================
# SMART CAMPUS LIFE MANAGER
# PSC MINI PROJECT
# ==================================================

students = []
assignments = []
expenses = []
marks_records = []


# ==================================================
# MODULE 1: ATTENDANCE MANAGER
# ==================================================

def attendance_manager():

    while True:

        print("\n===== ATTENDANCE MANAGER =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Attendance")
        print("5. Attendance Report")
        print("6. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":

            name = input("Enter student name: ")
            roll = input("Enter roll number: ")

            total = int(input("Enter total classes: "))
            attended = int(input("Enter attended classes: "))

            if total <= 0 or attended < 0 or attended > total:
                print("Invalid attendance details!")
                continue

            percentage = (attended / total) * 100

            student = {
                "name": name,
                "roll": roll,
                "total": total,
                "attended": attended,
                "percentage": percentage
            }

            students.append(student)

            print("Student added successfully!")

        elif choice == "2":

            if len(students) == 0:
                print("No student records found.")

            for student in students:

                print("\nName:", student["name"])
                print("Roll:", student["roll"])
                print("Attendance:",
                      round(student["percentage"], 2), "%")

        elif choice == "3":

            roll = input("Enter roll number to search: ")
            found = False

            for student in students:

                if student["roll"] == roll:

                    print("Student found!")
                    print("Name:", student["name"])
                    print("Attendance:",
                          round(student["percentage"], 2), "%")

                    found = True
                    break

            if found == False:
                print("Student not found.")

        elif choice == "4":

            roll = input("Enter roll number: ")
            found = False

            for student in students:

                if student["roll"] == roll:

                    total = int(input("Enter new total classes: "))
                    attended = int(input("Enter new attended classes: "))

                    if total <= 0 or attended < 0 or attended > total:
                        print("Invalid attendance details!")
                        found = True
                        break

                    student["total"] = total
                    student["attended"] = attended
                    student["percentage"] = (attended / total) * 100

                    print("Attendance updated!")
                    found = True
                    break

            if found == False:
                print("Student not found.")

        elif choice == "5":

            eligible = 0
            not_eligible = 0

            for student in students:

                if student["percentage"] >= 75:
                    eligible += 1
                else:
                    not_eligible += 1

            print("Total Students:", len(students))
            print("Eligible:", eligible)
            print("Not Eligible:", not_eligible)

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


# ==================================================
# MODULE 2: ASSIGNMENT TRACKER
# ==================================================

def assignment_tracker():

    while True:

        print("\n===== ASSIGNMENT TRACKER =====")
        print("1. Add Assignment")
        print("2. View Assignments")
        print("3. Search Assignment")
        print("4. Mark Assignment Completed")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":

            name = input("Enter assignment name: ")
            subject = input("Enter subject: ")
            deadline = input("Enter deadline: ")

            assignment = {
                "name": name,
                "subject": subject,
                "deadline": deadline,
                "status": "Pending"
            }

            assignments.append(assignment)

            print("Assignment added successfully!")

        elif choice == "2":

            if len(assignments) == 0:
                print("No assignments available.")

            for assignment in assignments:

                print("\nAssignment:", assignment["name"])
                print("Subject:", assignment["subject"])
                print("Deadline:", assignment["deadline"])
                print("Status:", assignment["status"])

        elif choice == "3":

            search = input("Enter assignment name: ")
            found = False

            for assignment in assignments:

                if assignment["name"].lower() == search.lower():

                    print("Assignment Found!")
                    print("Subject:", assignment["subject"])
                    print("Deadline:", assignment["deadline"])
                    print("Status:", assignment["status"])

                    found = True
                    break

            if found == False:
                print("Assignment not found.")

        elif choice == "4":

            search = input("Enter assignment name: ")
            found = False

            for assignment in assignments:

                if assignment["name"].lower() == search.lower():

                    assignment["status"] = "Completed"
                    print("Assignment marked completed!")

                    found = True
                    break

            if found == False:
                print("Assignment not found.")

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


# ==================================================
# MODULE 3: EXPENSE MANAGER
# ==================================================

def expense_manager():

    while True:

        print("\n===== EXPENSE MANAGER =====")
        print("1. Set Monthly Budget")
        print("2. Add Expense")
        print("3. View Expenses")
        print("4. Total Expenses")
        print("5. Remaining Budget")
        print("6. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":

            budget = float(input("Enter monthly budget: "))

            if budget < 0:
                print("Invalid budget!")
                continue

            global monthly_budget
            monthly_budget = budget

            print("Budget saved successfully!")

        elif choice == "2":

            category = input("Enter expense category: ")
            amount = float(input("Enter expense amount: "))

            if amount <= 0:
                print("Invalid expense amount!")
                continue

            expense = {
                "category": category,
                "amount": amount
            }

            expenses.append(expense)

            print("Expense added successfully!")

        elif choice == "3":

            if len(expenses) == 0:
                print("No expenses recorded.")

            for expense in expenses:

                print("Category:", expense["category"])
                print("Amount: Rs.", expense["amount"])

        elif choice == "4":

            total = 0

            for expense in expenses:
                total = total + expense["amount"]

            print("Total Expenses: Rs.", total)

        elif choice == "5":

            if "monthly_budget" not in globals():
                print("Please set your budget first.")
                continue

            total = 0

            for expense in expenses:
                total = total + expense["amount"]

            remaining = monthly_budget - total

            print("Monthly Budget: Rs.", monthly_budget)
            print("Total Expenses: Rs.", total)
            print("Remaining Budget: Rs.", remaining)

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


# ==================================================
# MODULE 4: MARKS CALCULATOR
# ==================================================

def marks_calculator():

    while True:

        print("\n===== MARKS CALCULATOR =====")
        print("1. Calculate Marks")
        print("2. View Marks Records")
        print("3. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":

            name = input("Enter student name: ")
            subjects = int(input("Enter number of subjects: "))

            if subjects <= 0:
                print("Invalid number of subjects!")
                continue

            total = 0
            valid = True

            for i in range(subjects):

                mark = float(input("Enter marks: "))

                if mark < 0 or mark > 100:
                    print("Marks must be between 0 and 100.")
                    valid = False
                    break

                total = total + mark

            if valid == False:
                continue

            percentage = total / subjects

            if percentage >= 90:
                grade = "A+"
            elif percentage >= 80:
                grade = "A"
            elif percentage >= 70:
                grade = "B"
            elif percentage >= 60:
                grade = "C"
            elif percentage >= 40:
                grade = "D"
            else:
                grade = "Fail"

            record = {
                "name": name,
                "total": total,
                "percentage": percentage,
                "grade": grade
            }

            marks_records.append(record)

            print("\n===== RESULT =====")
            print("Student:", name)
            print("Total Marks:", total)
            print("Percentage:", round(percentage, 2), "%")
            print("Grade:", grade)

        elif choice == "2":

            if len(marks_records) == 0:
                print("No marks records available.")

            for record in marks_records:

                print("\nStudent:", record["name"])
                print("Total:", record["total"])
                print("Percentage:",
                      round(record["percentage"], 2), "%")
                print("Grade:", record["grade"])

        elif choice == "3":
            break

        else:
            print("Invalid choice!")


# ==================================================
# MAIN MENU
# ==================================================

def main():

    while True:

        print("\n======================================")
        print("       SMART CAMPUS LIFE MANAGER")
        print("======================================")

        print("1. Attendance Manager")
        print("2. Assignment Tracker")
        print("3. Expense Manager")
        print("4. Marks Calculator")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            attendance_manager()

        elif choice == "2":
            assignment_tracker()

        elif choice == "3":
            expense_manager()

        elif choice == "4":
            marks_calculator()

        elif choice == "5":
            print("Thank you for using Smart Campus Life Manager!")
            break

        else:
            print("Invalid choice! Please try again.")


# Start Program
main()
