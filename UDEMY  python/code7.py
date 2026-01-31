person={"name":"manish kumar","gender":"M","address":"nawalgarh","no":"1234547"}

key=input("what do u want to know about the person").lower()

result=person.get(key,"invalid info")

print(result)