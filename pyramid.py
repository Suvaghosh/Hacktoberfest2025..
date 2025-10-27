# Program to print a pyramid pattern

# Take input from the user
rows = int(input("Enter number of rows: "))

# Outer loop for each row
for i in range(1, rows + 1):
    # Print spaces
    print(" " * (rows - i), end="")
    # Print stars
    print("* " * i)
