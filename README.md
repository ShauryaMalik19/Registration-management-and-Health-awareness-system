# Health Awareness Campaign Registration System

A command-line Python app for managing campus health awareness campaigns. Students register once, then sign up for campaigns like blood donation camps, nutrition drives and mental health sessions. Organizers can see who joined what.

Built with plain Python (no external libraries) as a course project for *Problem Solving and Introduction to Python* during my first year at VIT Bhopal.

## Why I built it

Colleges run lots of health events, but sign-ups usually happen on paper or in scattered spreadsheets. That makes it hard to know who registered and who joined which campaign. This app puts registration, the campaign list and sign-ups in one place. The full problem statement is in [statement.md](statement.md).

## Features

- **Student registration:** name, registration number, branch, and hosteller or day scholar. Duplicate registration numbers are rejected.
- **Health tips:** a short list of everyday health advice.
- **Campaign list:** every upcoming campaign with its date, time and venue.
- **Campaign sign-up:** a registered student joins a campaign using their registration number. The app blocks invalid campaign numbers and double sign-ups.
- **Student list:** every registered student, with the campaigns they joined.

## Demo

```
===============================
    Health Care Campaign
===============================
1. Student Registration
2. Show Health Awareness Information
3. View Campaigns
4. Register for a Campaign
5. Display Registered Students
6. Exit
===============================
Enter your choice: 4
_____ Campaign Registration _____
Enter your registration number: 26BCE10001
...
Enter the campaign number you want to join: 2
Aarav Sharma successfully registered for 'Nutrition Awareness Camp'!

Enter your choice: 5
_____ Registered Students _____
Student 1
Name: Aarav Sharma
Registration number: 26BCE10001
Branch: CSE
Type: Hosteller
Campaigns: Nutrition Awareness Camp
```

*(The student in this demo is made up.)*

## How it works

The program is split into one module per menu option, so each feature can be changed without touching the others.

| File | What it does |
|------|--------------|
| `main.py` | Holds the student and campaign lists, shows the menu, and calls the right function |
| `Register_student.py` | Collects student details and checks for duplicate registration numbers |
| `displayHealthAwareness.py` | Prints the health tips |
| `viewCAMPAIGN.py` | Prints the campaign list |
| `registercampaign.py` | Finds the student, validates the campaign number, and records the sign-up |
| `display_stu.py` | Prints every student and the campaigns they joined |

Each student is a dictionary, and each one keeps a list of the campaigns they joined. All students are stored in one list in `main.py`, which is passed into the functions that need it.

## Run it

You need Python 3.7 or newer. There are no packages to install.

```bash
git clone https://github.com/ShauryaMalik19/Registration-management-and-Health-awareness-system.git
cd Registration-management-and-Health-awareness-system
python3 main.py
```

Type the number of a menu option and press Enter. Choose 6 to exit.

## Limitations

- Data is kept in memory only, so everything is lost when the program closes.
- Campaigns are written directly in `main.py`. To add one, edit the `campaign` list.
- There's no login, and registrations can't be edited or deleted.

## What's next

- Save students and campaigns to a JSON file or SQLite so data survives a restart
- Add `pytest` tests for registration and sign-up
- Let organizers add campaigns from the menu
