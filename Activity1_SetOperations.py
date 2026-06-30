
# Set of integers
my_set = {1, 2, 3}
print("Integer Set:")
print(my_set)

# Mixed data type set
my_set = {1.0, "Hello", (1, 2, 3)}
print("\nMixed Data Type Set:")
print(my_set)

# Duplicate values are removed automatically
my_set = {1, 2, 3, 4, 3, 2}
print("\nSet Without Duplicates:")
print(my_set)

# Create set from list
my_set = set([1, 2, 3, 2])
print("\nSet Created from List:")
print(my_set)

# Remove an element
num_set = set([0, 1, 3, 4, 5])
print("\nOriginal Set:")
print(num_set)

num_set.pop()

print("After Removing One Element:")
print(num_set)