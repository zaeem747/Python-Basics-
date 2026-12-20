class Empolyee:
    a = 1
    @classmethod
    def show(cls):
        print(f"The class Attribute of a is {cls.a}")

e  = Empolyee()
e.a = 45

e.show()