class Empolyee:
    company = "IISAT"
    def show(self,name, salary):
        print(f"The empolyee is {name} and the salary is {salary}")

class Coder:
    language = "Python"
    def printlanguage(self):
        print(f"The Lanuage of Coder is {self.language}")

class Programmer(Empolyee,Coder):
    company = "IISAT Tech"
    # def show(self,name, salary):
    #     print(f"The Programmer is {name} and the salary is {salary}")
    
    def showLanguage(self,language,name):
        print(f"The empolyee is {name} and he is good {language}")

e = Empolyee()
p = Programmer()

p.show("Umar",120000)
p.showLanguage("Java","Zaeem")
p.printlanguage()
print(e.company, p.company)