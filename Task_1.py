# Define the minimum size of the zander
size_limit = 42

# Ask the zander's length in centimeters from the fisher
length = float(input("Enter the length of the zander in centimeters: "))

# Check if the zander meets the size limit
if length < size_limit:
    difference = size_limit - length
    print(f"Release the fish back into the lake. It is {difference: .2f} cm below the size limit.")
else:
    print("The fish meets the size limit. You can keep it")
