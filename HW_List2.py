# Change Element: Change the second element of a list to 200 and print the updated list.
# Append Element: Add 600 o the end of a list and print the new list.
# Insert Element: Insert 300 at the third position (index 2) of a list and print the result.
# Remove Element (by value): Remove 600 from the list and print the list.
# Remove Element (by index): Remove the element at index 0 from the list print the list.


a = [100, 150, 250, 400, 500]

# 1. Change the second element to 200
a[1] = 200
print("Sample list:", a)

# 2. Append 600 to the end of the list
a.append(600)
print("After appending 600:", a)

# 3. Insert 300 at index 2 (third position)
a.insert(2, 300)
print("After inserting 300:", a)

# 4. Remove 600 by value
a.remove(600)
print("After removing 600:", a)

# 5. Remove the element at index 0
a.pop(0)
print("After removing the element at index 0:", a)