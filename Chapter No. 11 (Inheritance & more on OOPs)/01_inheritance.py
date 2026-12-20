class Empolyee:
    company = "IISAT"
    def show(self,name, salary):
        print(f"The empolyee is {name} and the salary is {salary}")

class Programmer(Empolyee):
    company = "IISAT Tech"
    # def show(self,name, salary):
    #     print(f"The Programmer is {name} and the salary is {salary}")
    
    def showLanguage(self,language,name):
        print(f"The empolyee is {name} and he is good {language}")

e = Empolyee()
p = Programmer()

print(e.company, p.company)