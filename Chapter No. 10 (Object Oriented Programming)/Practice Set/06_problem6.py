# Can you change the self-parameter inside a class to something else (say
# “harry”). Try changing self to “slf” or “harry” and see the effects.

import random

class Train:
    def __init__(slf, trainNo):
        slf.trainNo = trainNo
    def book(slf, fro, to):
        print(f"Ticket is Booked on {slf.trainNo} From {fro} To {to}")
    def getStatus(slf):
        print(f"Train No: {slf.trainNo} is running successfully")
    def getFare(slf, fro, to):
        print(f"Ticket is Booked on {slf.trainNo} From {fro} To {to} is {random.randint(222, 5555)}")

t = Train(4564647)
t.book("Lahore","Karachi")
t.getStatus()
t.getFare("Lahore","Karachi")