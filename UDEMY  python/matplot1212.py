import matplotlib.pyplot as plt
x=[1,2,3,4]
y=[1500,1200,2000,1800]
# plt.plot(x,y)
# plt.show()

legend=["january","mansi","mohit","manis"]
plt.xticks(x,legend)
# plt.plot(x,y)
# plt.show()
plt.bar(x,y)
plt.ylabel("sales")
plt.title("persons")
plt.show()

 
# import matplotlib.pyplot as plt
# x = [1, 2, 3, 4]
# y = [1500, 1200, 1100, 1800]
# plt.plot(x, y)
# plt.show(block=True)
