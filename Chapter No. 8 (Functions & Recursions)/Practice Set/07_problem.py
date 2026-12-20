# Write a python function to remove a given word from a list ad strip it at the same time

def rem(l, name):
    n = []
    for item in l:
        if not(item == name):
            n.append(item.strip(name))
    return n

l = ["Zaeem","Harry","Jerry","rry"]

r = rem(l, "rry")
print(r)