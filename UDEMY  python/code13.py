data_valid=False
while data_valid==False:
    grade1=input("Enter the grade of test 1:")
    try:
        grade1=float(grade1)
    except:
        print("invalid value")
        continue
    if grade1<0 or grade1>10:
        print("grade should be between 0 and 10")
        continue
    else:
        data_valid=True
        
data_valid=False
while data_valid==False:
    grade2=input("Enter the grade of test 2:")
    try:
        grade2=float(grade2)
    except:
        print("invalid value")
        continue
    if grade2<0 or grade2>10:
        print("grade should be between 0 and 10")
        continue
    else:
        data_valid=True
        
data_valid=False
while data_valid==False:
    total_classes=input("Enter the total no of classes :")
    try:
        total_classes=float(total_classes)
    except:
        print("invalid value")
        continue
    if total_classes<=0:
        print("the number of classes should be more or equal to 0")
        continue
    else:
        data_valid=True
   
data_valid=False
while data_valid==False:
    absences=input("Enter no of absencent classes :")
    try:
        absences=float(absences)
    except:
        print("invalid value")
        continue
    if absences<0 or absences>total_classes:
        print("the number of classes should be more or equal to 0")
        continue
    else:
        data_valid=True 
        
avg_grade=(grade1+grade2)/2
attendence=(total_classes-absences)/total_classes

print("avg grade:",round(avg_grade,2))
print("attendence rate:",str(round((attendence*100),2))+'%')

if(avg_grade>=6):
    if(attendence>=0.8):
        print("student was approved")
    else:
        print("student doest has enough attendence")
elif(attendence>=0.8):
    print("student has less attendence")
else:
    print("he got cooked") 