# Ask the user to enter the cabin class
cabin_class = input("Enter the name of the cabin class (LUX, A, B or C): ").strip().upper()

# Determine and print the description according to the entered cabin class
if cabin_class == "LUX":
    print("Upper-deck cabin with a balcony.")
elif cabin_class == "A":
    print("Above the car deck, equipped with a window..")
elif cabin_class == "B":
    print("Windowless cabin above the car deck.")
elif cabin_class == "C":
    print("Windowless cabin below the car deck..")
else:
    print("Invalid cabin class.")