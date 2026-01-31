blog_post=[" ","The 10 coolest maths function in python","How to make a http request in python","how a man can be gay!"]

for post in blog_post:
    if post == " ":
        continue
    else:
     print(post)

print("-----------------")

mystring = "this is a string"

for char in mystring:
    print(char)
    
print("___________________")

for x in range (0,10):
    print(x)
    
print("________________")

person = {'Name':'manish','age':'20'}

for key in person:
    print(key,":",person[key])
    
print("-------------------")

blog_post={"python":["The 10 coolest maths function in python","How to make a http request in python","how a man can be gay!"],"java":["hat","who are you"]}

for category in blog_post:
    print("posts abt",category)
    for pst in blog_post[category]:
        print(post)

