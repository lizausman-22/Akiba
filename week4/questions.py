#Quesrion 1: Mutable vs Immutable Objects
# --- Mutable: list ---
my_list = [1, 2, 3]
print("Original list:", my_list)
print("id(my_list) before:", id(my_list))

my_list[0] = 99          # in-place modification
my_list.append(4)

print("After modification:", my_list)
print("id(my_list) after: ", id(my_list))   # same id → same object

print()

# --- Immutable: string ---
my_string = "hello"
print("Original string:", my_string)
print("id(my_string) before:", id(my_string))

# my_string[0] = 'H'   # TypeError: 'str' object does not support item assignment

# The only way to “change” it is to create a new string
new_string = "H" + my_string[1:]
print("new_string:", new_string)
print("id(new_string):", id(new_string))     # different id → new object
print("Original still:", my_string)           # unchanged
print("id(my_string) still:", id(my_string))  # same as before

#Question 3: Shared References and Side Effects
#Rewrite that avoids the shared mutation:
numbers = [1, 2, 3]
values = numbers.copy()   # or numbers[:]  or list(numbers)

values.append(4)

print(numbers)   # [1, 2, 3]
print(values)    # [1, 2, 3, 4]

#Question 4: Function Arguments and Mutability
#Modified version that does not alter the original list:

def update_list(items):
    new_items = items.copy()  # or items[:] or list(items)
    new_items.append(100)
    return new_items


scores = [50, 60, 70]
updated = update_list(scores)

print(scores) # [50, 60, 70]  (unchanged)
print(updated) # [50, 60, 70, 100]

#Question 5: Memory Management and Garbage Collection
a = [10, 20, 30]
print("a =", a)

b = a
print("b =", b)
print("a and b are the same object:", a is b)

del a
print("After del a")
print("b still works:", b)