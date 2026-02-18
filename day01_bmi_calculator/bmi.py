def overall_bmi(weight, height): 
    bmii = weight / (height **2)
    return bmii
def classify_bmi(bmi):
    if bmi < 18.5:
        return "underweight"
    elif 18.5 <= bmi < 25:
        return "normal weight"
    elif 25 <= bmi < 30:
        return "overweight"
    else:
        return "obese"
try:
    weight = float(input("what is your weight(in kg)?"))
    height = float(input("what is your height(in m)?"))

    if height <= 0:
        print("height cannot be zero or negative")
    else:
        bmi = overall_bmi(weight, height)
        category = classify_bmi(bmi)
        print(f"your BMI is {bmi:.2f}")
        print(f"you are {category}")
except ValueError:
    print("Please enter valid numbers.")