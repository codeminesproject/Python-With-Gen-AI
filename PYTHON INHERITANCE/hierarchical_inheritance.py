
class Parent:

    def displayParent(self):
        print("This is Parent Function")

class Child1(Parent):

    def displayChild1(self):
        print("This is Child 1 Function")

class Child2(Parent):

    def displayChild2(self):
        print("This is Child 2 Function")

obj1 = Child1()
obj1.displayParent()
obj1.displayChild1()

obj2 = Child2()
obj2.displayChild2()
obj2.displayParent()