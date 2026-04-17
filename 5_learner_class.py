
class Learner:
    def __init__(self):
        self.roll_no         = input("Roll Number      : ")
        self.full_name       = input("Full Name        : ")
        self.address         = input("Address          : ")
        self.enrollment_year = input("Enrollment Year  : ")
        self.program         = input("Program          : ")
        self.group           = input("Group            : ")

    def show(self):
        print("\n" + "*" * 45)
        print("         Learner Information")
        print("*" * 45)
        print(f"  Roll Number     : {self.roll_no}")
        print(f"  Full Name       : {self.full_name}")
        print(f"  Address         : {self.address}")
        print(f"  Enrollment Year : {self.enrollment_year}")
        print(f"  Program         : {self.program}")
        print(f"  Group           : {self.group}")
        print("*" * 45)


student = Learner()
student.show()
