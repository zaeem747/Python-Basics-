class Empolyee:
    a = 1
    @classmethod
    def show(cls):
        print(f"The class Attribute of a is {cls.a}")

    @property
    def name(self):
        return f"{self.fname} {self.lname}" 
    
    @name.setter
    def name(self, value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]

e  = Empolyee()
e.a = 45
e.name = "Zaeem Ali"
print(e.fname,e.lname)
e.show()