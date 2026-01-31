# persons=["manish","jangir","2006","india"]
persons={"first_name":"manish","last_name":"jangir","dob":"2006","place":"india"}
print(type(persons))
print(persons["first_name"])
persons["dob"]="2007"
print(persons)
persons["wife"]="no"
print(persons)
persons.clear()
print(persons)