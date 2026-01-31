import matplotlib.pyplot as plt
import time as t

times=[]
mistakes=0

print("this program will help you to type faster. you will have to type the word 'manish' as fast as you can for five times")
input("press enter to continue.")

while len(times) < 5:
    start=t.time()
    word=input("Type the word:")
    end=t.time()
    time_elapsed=end-start
    times.append(time_elapsed)
    
    if(word.lower()!="manish"):
        mistakes+=1
        
print("you made"+str(mistakes)+"mistakes.")
print("now lets see your evolution")

t.sleep(5)

x=[1,2,3,4,5]
y=times
plt.plot(x,y)
legend=["1","2","3","4","5"]
plt.xticks(x,legend)
plt.ylabel("time in seconds")
plt.xlabel("attempts")
plt.title("typing evolution")
plt.show()