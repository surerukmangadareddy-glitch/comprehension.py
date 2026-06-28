# List comprehension: Generate squares of numbers from 1 to 10
square_list = [x**2 for x in range(1, 11)]

# Set comprehension: Create a set of unique squares
square_set = {x**2 for x in range(1, 11)}

# Dictionary comprehension: Map numbers to their squares
square_dict = {x: x**2 for x in range(1, 11)}

# Display the results
print("List of Squares:")
print(square_list)

print("\nSet of Unique Squares:")
print(square_set)

print("\nDictionary of Numbers and Their Squares:")
print(square_dict)
