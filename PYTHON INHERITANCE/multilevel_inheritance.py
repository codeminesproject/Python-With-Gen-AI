
class GrandParent:

    def displayGrandParent(self):
        print("This is Grand Parent Function")

class Parent(GrandParent):

    def displayParent(self):
        print("This is Parent Function")

class Child(Parent):

    def displayChild(self):
        print("This is Child Function")

obj = Child()
obj.displayChild()
obj.displayGrandParent()
obj.displayParent()
