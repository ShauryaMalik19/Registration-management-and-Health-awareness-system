# Lists all upcoming campaigns with their details.

def viewCAMPAIGN(campaign):
    print("_____ Upcoming Health Care Campaigns _____")
    for i, camp in enumerate(campaign, start=1):
        print(f"Campaign {i}")
        print("Name:", camp["Name"])
        print("Date:", camp["Date"])
        print("Time:", camp["Time"])
        print("Venue:", camp["Venue"])
        print()
