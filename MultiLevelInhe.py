# Write Python Code to Demonstrate multi level inheritance
class DemoA:
    def __init__(self):
        print("Hello I Am Constructor of Demo A Class")
    
    def Message_1(self):
        print("Hello I Am Another Method of Class Demo A")
class DemoB(DemoA):
    def __init__(self):
        print("Hello I Am Constructor of Demo B Class")
    def Message_2(self):
        super().Message()
        print("Hello I Am Method of Class Demo B")
class DemoC(DemoB):
    def __init__(self):
        print("Hello I Am Constructor of Demo C Class")
    def Message(self):
        print("Hello I Am Method of Class Demo C")
print("This is the demo of Multi-level Inheritance")
C = DemoC()
C.Message()
C.Message_2()
C.Message_1()
