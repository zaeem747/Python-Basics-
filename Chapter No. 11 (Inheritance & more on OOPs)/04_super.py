class Empolyee:
    def __init__(self):
        print("Constructor of Empolyee")
    a = 1

class Programmer(Empolyee):
    def __init__(self):
        super().__init__()
        print("Constructor of Programmer")
    b = 2

class Manager(Programmer):
    def __init__(self):
        super().__init__()
        print("Constructor of Manager")
    c = 3

# e = Empolyee()
# print(e.a)
# p = Programmer()
# print(p.a,p.b)
m = Manager()
print(m.a,m.b,m.c)