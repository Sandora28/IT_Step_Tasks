# 1. დაწერეთ პროგრამა რომელიც მომხმარებელს ჰკითხავს წონას(კგ) და სიმაღლეს(მ), შეყვანილი მონაცემების 
# საფუძველზე გამოითვლის BMI-ს(Body Mass Index). ფორმულა: წონა გაყოფილი სიმაღლის კვადრატზე
# თუ BMI ნაკლებია 19-ზე, გამოიტანეთ ინფო რომ ის არის underweight
# თუ BMI არის 19 და 25 შორის, გამოიტანეთ ინფო რომ ის არის normalweight
# თუ BMI მეტია 25-ზე, გამოიტანეთ ინფო რომ ის არის overweight
print("BMI Calculator")
try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in meters (e.g. 1.75): "))

    if weight <= 0 or height <= 0:
        print("Weight and height must be positive.")
    else:
        bmi = weight / height ** 2
        print(f"Your BMI is {bmi}")

        if bmi < 19:
            print("You are underweight.")
        elif bmi <= 25:
            print("You are normal weight.")
        else:
            print("You are overweight.")
except ValueError:
    print("Please enter numbers only.")

# 2. დაწერეთ კალკულატორის პროგრამა, რომელიც მომხმარებელს შეეკითხება ორ რიცხვს და არითმეტიკულ ოპერატორს,
# შესაბამისი ოპერატორის საფუძველზე გამოითვლის ამ ორი რიცხვის შედეგს.
print("\nSimple Calculator")
try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    operator = input("Enter an arithmetic operator (+, -, *, /): ").strip()

    if operator == "+":
        print("The result is:", num1 + num2)
    elif operator == "-":
        print("The result is:", num1 - num2)
    elif operator == "*":
        print("The result is:", num1 * num2)
    elif operator == "/":
        print("The result is:", num1 / num2)
    else:
        print("Error: unknown operator.")
except ValueError:
    print("Please enter numbers only.")
except ZeroDivisionError:
    print("Error: cannot divide by zero.")
# 3. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება 3 რიცხვს, ჯერ შეამოწმეთ ეს რიცხვები არ უდრიდეს ერთმანეთს,
# თუ რომელიმე ორი ერთმანეთს უდრის, დაპრინტეთ რომ შეიყვანოს განსხვავებული რიცხვები. თუ რიცხვები განსხვავებულია, 
# იპოვეთ ყველაზე დიდი რიცხვი. არ გამოიყენოთ max ფუნქცია!
print("\nEnter three distinct numbers to find the largest one.")
try:
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    c = float(input("Enter the third number: "))

    if a == b or b == c or a == c:
        print("Please enter distinct numbers.")
    elif a > b and a > c:
        print("The largest number is:", a)
    elif b > c:
        print("The largest number is:", b)
    else:
        print("The largest number is:", c)
except ValueError:
    print("Please enter numbers only.")