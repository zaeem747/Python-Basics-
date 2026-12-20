# Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats)
# and get fare information of train running under Pakistan Railways.
import random

class Train:
    def __init__(self, trainNo):
        self.trainNo = trainNo
    def book(self, fro, to):
        print(f"Ticket is Booked on {self.trainNo} From {fro} To {to}")
    def getStatus(self):
        print(f"Train No: {self.trainNo} is running successfully")
    def getFare(self, fro, to):
        print(f"Ticket is Booked on {self.trainNo} From {fro} To {to} is {random.randint(222, 5555)}")

t = Train(4564647)
t.book("Lahore","Karachi")
t.getStatus()
t.getFare("Lahore","Karachi")
