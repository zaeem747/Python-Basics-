# Create a class “Programmer” for storing information of few programmers
# working at Microsoft.

class Programmers:
    company = "Google"

    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin

z = Programmers("Zaeem",200000,250250)
print(z.name, z.salary, z.pin, z.company)