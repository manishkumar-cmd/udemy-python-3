weight=float(input("enter your weight in kg:"))
height=float(input("enter your height in mt:"))
bmi=weight/(height**2)
print("your bmi is =",round(bmi,2))
if(bmi <= 18.5):
    print("underweight")
elif(bmi>18.5 and bmi<=24.9):
    print("normal weight")
elif(bmi>24.9 and bmi<=29.9):
    print("over weight")
else:
    print("obesity")