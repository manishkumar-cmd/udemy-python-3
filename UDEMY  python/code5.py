months=("january","february","march","april","may","june","july","august","september","november","december")
birthdate=input("Enter your DOB like:- dd-mm-yyy")
index=int(birthdate[3:5])-1
bd_month=months[index]
print("you born in this month",bd_month)