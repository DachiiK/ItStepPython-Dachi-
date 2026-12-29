inventory = ["apple", "banana", "orange",
             "apple", "kiwi", "apple"]
new_items = ["mango", "grape"]

print("Apple count:", inventory.count("apple"))
print("First orange index:", inventory.index("orange"))

inventory.extend(new_items)
print("Reversed:", inventory[::-1])
