'''
Program: staff_manager.py
Course: FODS
Assignment: 3
Description: Creates a Staff class with attributes emp_id, full_name, address, phone_number,
             marital_status, dependents, and salary. Supports adding multiple staff members,
             viewing records, and CSV file storage with try/except exception handling.
'''

import csv


class Staff:
    def __init__(self, emp_id, full_name, address, phone, marital_status, dependents, salary):
        self.__emp_id         = emp_id
        self.__full_name      = full_name
        self.__address        = address
        self.__phone          = phone
        self.__marital_status = marital_status
        self.__dependents     = dependents
        self.__salary         = salary

    def get_id(self):        return self.__emp_id
    def get_name(self):      return self.__full_name
    def get_salary(self):    return self.__salary
    def set_salary(self, s): self.__salary = s

    def to_dict(self):
        return {
            'emp_id'        : self.__emp_id,
            'full_name'     : self.__full_name,
            'address'       : self.__address,
            'phone_number'  : self.__phone,
            'marital_status': self.__marital_status,
            'dependents'    : self.__dependents,
            'salary'        : self.__salary
        }

    def show(self):
        print(f"  ID             : {self.__emp_id}")
        print(f"  Name           : {self.__full_name}")
        print(f"  Address        : {self.__address}")
        print(f"  Phone          : {self.__phone}")
        print(f"  Marital Status : {self.__marital_status}")
        print(f"  Dependents     : {self.__dependents}")
        print(f"  Salary         : {self.__salary}")


def write_csv(records):
    '''Write all staff records to staff.csv with exception handling.'''
    try:
        cols = ['emp_id', 'full_name', 'address', 'phone_number', 'marital_status', 'dependents', 'salary']
        with open('staff.csv', 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            for r in records:
                w.writerow(r.to_dict())
        return True
    except PermissionError:
        print("Error: Permission denied when saving staff.csv.")
        return False
    except Exception as e:
        print(f"Save failed: {e}")
        return False


def read_csv():
    '''Read staff records from staff.csv with exception handling.'''
    records = []
    try:
        with open('staff.csv', 'r', newline='') as f:
            for row in csv.DictReader(f):
                records.append(Staff(
                    row['emp_id'], row['full_name'], row['address'],
                    row['phone_number'], row['marital_status'],
                    row['dependents'], row['salary']
                ))
    except FileNotFoundError:
        print("No staff.csv found. Starting fresh.")
    except KeyError as e:
        print(f"Missing expected column in staff.csv: {e}")
    except Exception as e:
        print(f"Load failed: {e}")
    return records


# Load existing records on startup
staff_records = read_csv()

while True:
    print("\n--- Staff Manager ---")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Quit")
    option = input("Choice: ").strip()

    if option == '1':
        try:
            new = Staff(
                input("Employee ID     : "),
                input("Full Name       : "),
                input("Address         : "),
                input("Phone Number    : "),
                input("Marital Status  : "),
                input("Dependents      : "),
                input("Salary          : ")
            )
            staff_records.append(new)
            if write_csv(staff_records):
                print("Employee added and saved successfully.")
        except KeyboardInterrupt:
            print("\nEntry cancelled.")
        except Exception as e:
            print(f"Error adding employee: {e}")

    elif option == '2':
        try:
            if staff_records:
                print(f"\n{'=' * 45}")
                print(f"  Total Employees: {len(staff_records)}")
                print(f"{'=' * 45}")
                for emp in staff_records:
                    emp.show()
                    print("-" * 45)
            else:
                print("No employee records available.")
        except Exception as e:
            print(f"Error displaying records: {e}")

    elif option == '3':
        print("Exiting staff manager.")
        break

    else:
        print("Please enter 1, 2, or 3.")
