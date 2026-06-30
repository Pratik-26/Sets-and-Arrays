import array as arr

# Create array
array_num = arr.array('i', [1, 3, 5, 3, 7, 9, 3])

print("Original Array:")
print(array_num)

# Count occurrences
count = array_num.count(3)

print("\nOccurrences of 3:")
print(count)

# Reverse array
array_num.reverse()

print("\nReversed Array:")
print(array_num)