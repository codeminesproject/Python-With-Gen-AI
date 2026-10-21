
class Parent:

    def instituteDetails(self):
        print("Name: CodeMines Computer Institute")
        print("Address: Mumbai")
        print("Mobile: 9167519953")
    
    def __account(self):
        print("Account: XXXXXXXXXXXXXX")
        print("Net Banking Password: XXXXXXXXXXXXXx")

class Child(Parent):

    def studentDetails(self):
        print("Student Details")

obj = Child()
obj.studentDetails()
obj.instituteDetails()