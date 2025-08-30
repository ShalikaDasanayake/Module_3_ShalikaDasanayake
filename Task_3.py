# Program to ask gender and hemoglobin level

def hemoglobin_status(gender, hemoglobin_value):
    """
    Determine if hemoglobin value is low, normal, or high based on biological gender.
    Parameters:
    - gender (str): "male" or "female"
    - hemoglobin_value (float): hemoglobin value in g/l
    Returns:
    - str: status message
    """

# Define hemoglobin values for adult females and males
    gender = gender.lower()
    if gender == "female":
        if hemoglobin_value < 117:
            return "Low hemoglobin value"
        elif 117 <= hemoglobin_value <= 155:
            return "Normal hemoglobin value"
        else:
            return "High hemoglobin value"
    elif gender == "male":
        if hemoglobin_value < 134:
            return "Low hemoglobin value"
        elif 134 <= hemoglobin_value <= 167:
            return "Normal hemoglobin value"
        else:
            return "High hemoglobin value"
    else:
        return "Invalid gender input"

def main():
    gender = input("Enter biological gender (male/female): ")
    try:
        hemoglobin_value = float(input("Enter hemoglobin value (g/l): "))
    except ValueError:
        print("Invalid hemoglobin value input. Please enter a numeric value.")
        return
    result = hemoglobin_status(gender, hemoglobin_value)
    print(result)

# Run the main function
if __name__=="__main__":
    main()
