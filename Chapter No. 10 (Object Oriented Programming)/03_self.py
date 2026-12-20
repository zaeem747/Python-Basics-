# creating class
class Empolyee:
    language = "Python" #This is class attribute
    salary = 120000

    def info(self):
        print(f"The language is {self.language}")
    
    @staticmethod #for static, there is no need to pass arguments from object
    def greet():
        print("Good Morning")

# creating object
zaeem = Empolyee()
zaeem.info()
zaeem.greet()
zaeem.language = "Java" #This is instance attribute
print(zaeem.language, zaeem.salary)