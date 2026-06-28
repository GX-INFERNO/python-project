import matplotlib.pyplot as plt
a=["CAR","BUS","TRUCK"]
b=(50,25,25)
c=["blue","green","red"]
plt.pie(b,labels=a,colors=c,autopct='%.1f%%',startangle=90)

plt.show()
