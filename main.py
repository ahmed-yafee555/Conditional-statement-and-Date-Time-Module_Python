num = int(input("Enter a number"))


if(num % 2 == 0):
    print(f"The number {num} is Even")
else:
    print(f"The number {num} is Odd")
 
print()   
    
print(f"The number {num} is Even" if(num % 2 == 0) else f"The number {num} is Odd")




weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters"))

bmi = weight / (height ** 2)

print(f"Your BMI is : {bmi}")

if bmi < 18.5:
    category = "Underweight"
elif 18.5 <= bmi < 25:
    category = "Normal weight: You are healthy"
elif 25 <= bmi < 30:
    category = "Overweight"
else:
    category = "Obesity"
    
print(f"Your BMI is {bmi:.1f} ({category}).")