import time as t
t.localtime()
time_now=t.localtime()
print("Transaction completed at",str(time_now.tm_hour)+"h" + str(time_now.tm_min)+"m")
time_now=t.time()
print(time_now)
delivery_time=time_now+(86400*7)
print(delivery_time)