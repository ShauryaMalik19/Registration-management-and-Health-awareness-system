# Displays every registered student and the campaigns they joined.

def display_stu(students):
    print("_____ Registered Students _____")
    if len(students) == 0:
        print("No students registered yet.")
        return

    for i, s in enumerate(students, start=1):
        print(f"Student {i}")
        print("Name:", s["Name"])
        print("Registration number:", s["Registration_no"])
        print("Branch:", s["Branch"])
        print("Type:", s["Student_type"])
        if s["Campaigns"]:
            print("Campaigns:", ", ".join(s["Campaigns"]))
        else:
            print("Campaigns: none yet")
        print()
