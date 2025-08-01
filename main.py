weight=float(input("Enter your weight in KG"))
height=float(input("Enter your height meter"))
bmi=weight/height**2
print(bmi)
print(f"your BMI is {weight}/{height**2}")

if bmi<=18.5:
    print("you are underwight eat more mcdonalds!")
elif bmi>18.5 and bmi<=25:
    print("you are good and cool")
elif bmi>25 and bmi<=30:
    print("you are okay just be careful ur a little overweigth.......")
else:
    print("you are OBESE.... you need to eat less mcdonalds")