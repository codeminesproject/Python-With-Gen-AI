
class Parent:

    def displayParent(self):
        print("This is Parent Function")

class Guardian:

    def displayGuardian(self):
        print("This is Guardian Function")

class Child(Parent,Guardian):

    def displayChild(self):
        print("This is Child Function")

obj = Child()
obj.displayParent()
obj.displayGuardian()
obj.displayChild()