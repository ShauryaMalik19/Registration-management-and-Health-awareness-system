# Registers a new student and adds them to the students list.

def Register_student(students):
    print("___________ Student Registration ___________")

    name = input("Enter student's name: ").strip()
    reg_no = input("Enter registration number: ").strip().upper()

    if not name or not reg_no:
        print("Name and registration number cannot be empty.")
        return

    # Registration numbers must be unique.
    for s in students:
        if s["Registration_no"] == reg_no:
            print("A student with this registration number is already registered.")
            return

    branch = input("Enter branch name: ").strip()
    student_type = input("Hosteller or day scholar? ").strip()

    student = {
        "Name": name,
        "Registration_no": reg_no,
        "Branch": branch,
        "Student_type": student_type,
        "Campaigns": [],  # names of campaigns this student signs up for
    }
    students.append(student)
    print("Registration successful!")
