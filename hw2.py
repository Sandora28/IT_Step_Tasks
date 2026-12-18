# 1. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება მართკუთხა სამკუთხედის კათეტების სიგრძეს(მთელი დადებითი რიცხვი) და გამოითვლის 
# ამ სამკუთხედის ჰიპოთენუზის სიგრძეს და ფართობს.

# 2. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება წამების რაოდენობას და გამოიტანეთ საათების, წუთების და წამების
# რაოდენობა (მაგ. 20000 წამი არის  5 საათი, 33 წუთი, 20 წამი)

a = int(input("Enter the length of the first cathetus: "))
b = int(input("Enter the length of the second cathetus: "))
c=(a**2 + b**2)**0.5
area = (a*b)/2
print("Hypotenuse length: ", c)
print("Area: ", area)


seconds = int(input("Enter the number of seconds: "))
hours = seconds // 3600
minutes = (seconds % 3600) // 60
remaining_seconds = seconds % 60
print(f"{seconds} seconds is equal to {hours} hours, {minutes} minutes, and {remaining_seconds} seconds.")