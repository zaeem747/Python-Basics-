class BankAccount:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        self._name = value
        print(self._name)

ba = BankAccount("Zaeem")
print(ba.name)
ba.name = "Ali"