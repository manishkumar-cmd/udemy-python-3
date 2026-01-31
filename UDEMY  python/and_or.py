grade1=float(input("Enter the grade of test 1:"))
grade2=float(input("Enter the grade of test 2:"))
absences=int(input("Enter u r absences:"))
total_classes=int(input("Enter the total no of classes:"))

avg_grade=(grade1+grade2)/2
attendence=(total_classes-absences)/total_classes

print("avg grade:",round(avg_grade,2))
print("attendence rate:",str(round((attendence*100),2))+'%')

if(avg_grade>=6 and attendence>=0.8):
        print("student was approved")
elif(avg_grade<6 and attendence<0.8):
        print("student doesnt has enough attendence")
elif(attendence>=0.8):
    print("student has less attendence")
else:
    print("he got cooked") 