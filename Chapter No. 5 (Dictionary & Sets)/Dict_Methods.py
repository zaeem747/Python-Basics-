d = {} #empty dictionary

marks = {
    "Zaeem": 872,
    "Ali": 900,
    "Mehmet":888
}

# print(marks.items())
# print(marks.keys())
# print(marks.values())
marks.update({"Ali":899, "Osman":1000})
# print(marks)
# print(marks.get("Osman1")) #print None 
# print(marks["Osman1"]) #print an error
marks.pop("Zaeem")
print(marks)

