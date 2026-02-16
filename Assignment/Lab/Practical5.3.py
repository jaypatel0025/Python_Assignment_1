List1 = ['apple', 'banana', 'mango']

search = input("Enter fruit to search: ")

for fruit in List1:
    if fruit == search:
        print("Fruit found in list")
        break
else:
    print("Fruit not found")
