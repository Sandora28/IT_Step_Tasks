# 1. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება რიცხვს და გამოითვლის ამ რიცხვის ფაქტორიალს, შეგახსენებთ რომ ფაქტორიალი 
# არის ამ რიცხვის ნამრავლი ყველა მთელ რიცხვზე 1-მდე, ანუ 5-ის ფაქტორიალი არის 5 X 4 X 3 X 2 X 1 (დაწერეთ for ლუპის გამოყენებით)

# 2. დაწერეთ გამრავლების ტაბულა ციკლების გამოყენებით, მაგალითად ასეთი სახით:
# 1 * 1 = 1
# 1 * 2 = 2
# 1 * 3 = 3
# .........
# 9 * 7 = 63
# 9 * 8 = 72
# 9 * 9 = 81

# 3. ჩავთვალოთ რომ გვაქვს აპარატი, რომელშიც უნდა გადავიხადოთ რაღაც სერვისის გადასახადი, რომლის ღირებულებაც არის 50 ლარი,
# ხოლო აპარატი იღებს მხოლოდ 5, 10 და 20 ლარიან კუპიურებს და გვიბრუნებს ასევე ხურდას.

# დაწერეთ პროგრამა, რომელიც ბეჭდავს გადასახადი თანხის ოდენობას, შემდეგ მომხმარებელს სთხოვს მოათავსოს კუპიურა, თუ კუპიურა არ არის ვალიდური,
# დაბეჭდოს რომ შეიტანოს ვალიდური კუპიურა. თუ კუპიურა ვალიდურია, დაბეჭდოს რაც დარჩა გადასახდელი თანხა და კვლავ სთხოვოს მომხმარებელს კუპიურის 
# მოთავსება, მანამ სანამ, გადასახდელი თანხა არ განულდება. ბოლოს კი დაუწეროს რამდენი ეკუთვნის ხურდა. ანუ ბოლო იტერაციაზე თუ დარჩენილია 
# მაგალითად გადასახდელი თანხა 10 ლარი და მომხმარებელი შეიტანს 20 ლარიანს, დაუწეროს რომ ეკუთვნის 10 ლარი ხურდა.

#first task
factorial_number = int(input("Enter a number to calculate its factorial: "))
factorial_result = 1

if factorial_number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    factorial_result = 1
    for i in range(1, factorial_number + 1):
        factorial_result *= i
    print(f"The factorial of {factorial_number} is {factorial_result}")


# second task
for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i} * {j} = {i * j}")
    print()  


# third task
fee = 50
valid_banknotes = [5, 10, 20]
while fee > 0:
    print(f"Remaining fee: {fee} Lari")
    banknote = int(input("Insert a banknote (5, 10, or 20 Lari): "))
    
    if banknote not in valid_banknotes:
        print("Please insert a valid banknote (5, 10, or 20 Lari).")
        continue
    fee -= banknote
print(f"Payment complete. Change due: {-fee} Lari")