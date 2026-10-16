
"""
private property: to restrict property to exposed through object
In python we declare private property using __ (double underscore)
Private property accessible within class
"""

class Institute:

    name = "CodeMines Computer Institute"
    __balance = 123456

    def about(self):
        print("Name: CodeMines Computer Institute")
        print("Mobile: 9167519953")
        print("Email: santtoshupadhyay@gmail.com")
        print("Balance:",self.__balance)

    def __account(self):
        print("Account Number: XXXXXXXXXXXXXXXXXXX")
        print("Password: XXXXXXXXXXXX")
        

obj = Institute()
obj.about()
#obj.__account()

print("value of variable name:",obj.name)
print("value of variable balance:",obj.__balance)