def bmi_and_category(weight_kg, height_m):

    # Validate inputs
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive")

    # Calculate BMI
    bmi = weight_kg / (height_m * height_m)

    bmi = round(bmi, 2)

    # Find BMI category
    if bmi < 18.5:
        category = "Underweight"

    elif bmi < 25:
        category = "Normal"

    elif bmi < 30:
        category = "Overweight"

    else:
        category = "Obese"

    return bmi, category


print(bmi_and_category(70, 1.75))
print(bmi_and_category(95, 1.70))