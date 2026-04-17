
import csv

try:
    with open('records.csv', 'r', newline='') as csvfile:
        reader = csv.DictReader(csvfile)

        print("-" * 62)
        print("         Student Records")
        print("-" * 62)
        print(f"{'Name':<20} {'Roll No':<10} {'Program':<15} {'Year':<6} {'Group'}")
        print("-" * 62)

        for entry in reader:
            print(f"{entry['student_name']:<20} {entry['roll_no']:<10} {entry['program']:<15} {entry['year']:<6} {entry['group']}")

        print("-" * 62)

except FileNotFoundError:
    print("records.csv not found. Please add records first.")
except Exception as err:
    print(f"Error reading file: {err}")
