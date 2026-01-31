# grade1=float(input("Enter the grade of test 1:"))
# grade2=float(input("Enter the grade of test 2:"))
# absences=int(input("Enter u r absences:"))
# total_classes=int(input("Enter the total no of classes:"))

# avg_grade=(grade1+grade2)/2
# attendence=(total_classes-absences)/total_classes

# print("avg grade:",round(avg_grade,2))
# print("attendence rate:",str(round((attendence*100),2))+'%')

# if(avg_grade>=6):
#     if(attendence>=0.8):
#         print("student was approved")
#     else:
#         print("student doest has enough attendence")
# elif(attendence>=0.8):
#     print("student has less attendence")
# else:
#     print("he got cooked") 


    
    
data_valid=False
while data_valid==False:
    grade1=float(input("Enter the grade of test 1:"))
    if grade1<0 or grade1>10:
        print("grade should be between 0 and 10")
        continue
    else:
        data_valid=True
        
data_valid=False
while data_valid==False:
    grade2=float(input("Enter the grade of test 2:"))
    if grade2<0 or grade2>10:
        print("grade should be between 0 and 10")
        continue
    else:
        data_valid=True
        
data_valid=False
while data_valid==False:
    total_classes=int(input("Enter the total no of classes :"))
    if total_classes<=0:
        print("the number of classes should be more or equal to 0")
        continue
    else:
        data_valid=True
   
data_valid=False
while data_valid==False:
    absences=int(input("Enter no of absencent classes :"))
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