f=open("test.txt","x")
f.write("\n the test will be appended to the file")
f=open("test.txt")
print(f.read())