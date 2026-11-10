
# Student Marks Manager

# 1. Create a list of student marks
original_marks = [75, 80, 65, 90, 85]

# 2. Assign the original list to another variable
shared_reference = original_marks

# 3. Create an independent copy of the original list
copied_marks = original_marks.copy()

# 4. Add a new mark to the copied list
copied_marks.append(95)

# 5. Display all three lists
print("Original marks:", original_marks)
print("Shared reference:", shared_reference)
print("Copied marks:", copied_marks)

print()

# 6. Compare the lists using is and ==
print("Original and shared reference are identical:", original_marks is shared_reference)

print("Original and copied lists have equal values:", original_marks == copied_marks)

print("Original and copied lists are identical:", original_marks is copied_marks)
#Expected Output
#Original marks: [75, 80, 65, 90, 85]
#Shared reference: [75, 80, 65, 90, 85]
#Copied marks: [75, 80, 65, 90, 85, 95]

#Original and shared reference are identical: True
#Original and copied lists have equal values: False
#Original and copied lists are identical: False