import random
people=[]
for x in range(0,4):
    person=input("Enter a name ---")
    people.append(person)
    
index=random.randint(0,3)

random_person=people[index]

print("picked a random name--",random_person)