
class Parent:

    def displayParent(self):
        print("This is Parent Function")

class Child1(Parent):

    def displayChild1(self):
        print("This is Child 1 Function")

class Child2(Parent):

    def displayChild2(self):
        print("This is Child 2 Function")


class GrandChild(Child1,Child2):

    def displayGrandChild(self):
        print("This is Grand Child Function")

obj = GrandChild()

obj.displayParent()
obj.displayChild2()
obj.displayChild1()
obj.displayGrandChild()