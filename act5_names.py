names = []

for i in range(5):
    name = input("Enter a name: ")
    names.append(name)

print("\nNames in Reverse Order:", names[::-1])
print("Names in Alphabetical Order:", sorted(names))
print("Original List:", names)
