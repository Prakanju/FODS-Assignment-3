
import csv
import os

name    = input("Enter student name: ")
roll    = input("Enter roll number: ")
prog    = input("Enter program: ")
yr      = input("Enter year: ")
grp     = input("Enter group: ")

try:
    file_exists = os.path.isfile('records.csv')

    with open('records.csv', 'a', newline='') as csvfile:
        cols   = ['student_name', 'roll_no', 'program', 'year', 'group']
        writer = csv.DictWriter(csvfile, fieldnames=cols)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            'student_name': name,
            'roll_no'     : roll,
            'program'     : prog,
            'year'        : yr,
            'group'       : grp
        })

    print("\nStudent record added successfully!")

except Exception as err:
    print(f"Something went wrong: {err}")
