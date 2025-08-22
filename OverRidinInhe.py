# Write Python Code to Demonstrate Method Overriding also implement
#super keyword
class DemoA:
    def __init__(self):
        print("Hello I Am Constructor of Demo A Class")
    def Message(self):
        print("Hello I Am Method of Class Demo A")
    def Message_1(self):
        print("Hello I Am Another Method of Class Demo A")
class DemoB(DemoA):
    def __init__(self):
        print("Hello I Am Constructor of Demo B Class")
    def Message(self):
        super().Message()
        print("Hello I Am Method of Class Demo B")

print("This is the demo of Inheritance with overriding")
B = DemoB()
B.Message()
B.Message_1()
