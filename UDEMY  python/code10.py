import random
number = random.randint(0,5)
guess = input("im thinking about a number can u guess it :")
while True:
    if guess == number :
        break 
    else:
        guess = int(input("nope tru again!"))
print("yes u got its",number)