# creating class
class Empolyee:
    language = "Python" #This is class attribute
    salary = 120000

    #dunder methods which are automatically call
    def __init__(self, name, language, salary):
        self.name = name
        self.language = language
        self.salary = salary
        print("I am Making a Object")

    def info(self):
        print(f"The language is {self.language}")
    
    @staticmethod #for static, there is no need to pass arguments from object
    def greet():
        print("Good Morning")

# creating object
zaeem = Empolyee("Zaeem","JavaScript",120000)
zaeem.info()
zaeem.greet()
zaeem.language = "Java" #This is instance attribute
print(zaeem.name,zaeem.language, zaeem.salary)