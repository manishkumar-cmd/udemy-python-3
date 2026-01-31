# import random

# color=["red","blue","green","pink","black","white"]

# index=random.randint(0,5)

# guess=input("enter a color name")

# for rang in color:
#     if color == guess :
#         print("you got it !! its.. ",index)
        
import random        
colors=["red","blue","green","pink","black","white"]

while True:
    color=colors[random.randint(0,len(colors)-1)]
    guess=input("guess the color!!")
 
    while True:
        if(color==guess.lower()):
            break
        else:
            guess=input("ht looser!")
    print("you won ",color)
        
    play_again=input("lets play again,, type no to quit")
    
    if play_again.lower()=="no":
        break
print("nice game hope u enjoyed")
    