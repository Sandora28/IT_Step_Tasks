# 1. მოცემულია ტექსტი:
sentence = "Python is an interesting programming language"

# შეასრულეთ შემდეგი მოქმედებები:
# 1. დაბეჭდეთ სტრინგის სრული სიგრძე.
# 2. დაბეჭდეთ პირველი 10 სიმბოლო.
# 3. დაბეჭდეთ ბოლო 10 სიმბოლო.
# 4. შეცვალეთ interesting სიტყვით powerful.
# 5. დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
# 6. დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.
print("Length of the string:", len(sentence))
print("First 10 characters:", sentence[:10])
print("Last 10 char: " , sentence[-10:])
print(sentence.replace("interesting", "powerful"))
print(sentence.upper())
print(sentence.lower())




# 2. შექმენით შემდეგი ცვლადები(შემოაყვანინეთ მომხმარებელს):
# - name
# - surname
# - age
# - city
# - favorite_language
# - hobby

name = input("Enter your name: ").capitalize()
surname = input("Enter your surname: ").capitalize()
age = input("Enter your age: ")
city = input("Enter your city: ").capitalize()
favorite_language = input("Enter your favorite programming language: ").capitalize()
hobby = input("Enter your hobby: ").capitalize()
# თქვენი ცვლადების გამოყენებით დაბეჭდეთ ქვემოთ მოცემული ფორმატის მსგავსი ტექსტი:
# ========== MY PROFILE ==========

# Name: Giorgi Beridze
# Age: 22
# City: Tbilisi
# Favorite programming language: Python
# Hobby: Reading books

# ================================
print("========== MY PROFILE ==========\n")
print(f"Name: {name} {surname}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favorite programming language: {favorite_language}")
print(f"Hobby: {hobby}")