class Calculator:
    def __init__(self,f,s):
        self.f = f
        self.s = s

    def addition(self):
        add = self.f + self.s
        print(f"Answer: {add}")

    def subrtaction(self):
        sub = self.f - self.s
        print(f"Subrtaction: {sub}")

    def multiplication(self):
        multi = self.f * self.s
        print(f"Subrtaction: {multi}")

    def division(self):
        div = self.f / self.s
        print(f"Subrtaction: {div}")

f = int(input("Enter your first number: "))
s = int(input("Enter your second number: "))
cal = Calculator(f,s)
c = input("What your choice: ")

if c == "add":
    cal.addition()
elif c == "sub":
    cal.subrtaction()
elif c == "multi":
    cal.multiplication()
elif c == "div":
    cal.division()
else:
    print("Something Went wrong")