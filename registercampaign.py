# Signs an already-registered student up for one campaign.
from viewCAMPAIGN import viewCAMPAIGN


def registerCAMPAIGN(students, campaign):
    print("_____ Campaign Registration _____")

    if len(students) == 0:
        print("Please register as a student first.")
        return

    reg_no = input("Enter your registration number: ").strip().upper()
    matching_stu = None
    for s in students:
        if s["Registration_no"] == reg_no:
            matching_stu = s
            break

    if matching_stu is None:
        print("Registration number not found.")
        return

    viewCAMPAIGN(campaign)
    try:
        choice = int(input("Enter the campaign number you want to join: "))
    except ValueError:
        print("Invalid number.")
        return

    # Reject 0 and negatives too: campaign[-1] would silently pick the last one.
    if choice < 1 or choice > len(campaign):
        print(f"Please enter a number from 1 to {len(campaign)}.")
        return

    selected_camp = campaign[choice - 1]
    if selected_camp["Name"] in matching_stu["Campaigns"]:
        print("You are already signed up for this campaign.")
        return

    matching_stu["Campaigns"].append(selected_camp["Name"])
    print(f"{matching_stu['Name']} successfully registered for '{selected_camp['Name']}'!")
