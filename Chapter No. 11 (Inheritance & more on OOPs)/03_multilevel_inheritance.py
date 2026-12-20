class Empolyee:
    a = 1

class Programmer(Empolyee):
    b = 2

class Manager(Programmer):
    c = 3

e = Empolyee()
print(e.a)
p = Programmer()
print(p.a,p.b)
m = Manager()
print(m.a,m.b,m.c)