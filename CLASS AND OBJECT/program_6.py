
class Institute:

    name = ""
    address = ""

    def __init__(self,p_name,p_address):
        self.name = p_name
        self.address = p_address

    def display(self):
        print("Value of name:",self.name)
        print("Value of Address:",self.address)


obj = Institute("CodeMines","Mumbai")
obj.display()

obj_1 = Institute("test","test")

obj_2 = Institute()