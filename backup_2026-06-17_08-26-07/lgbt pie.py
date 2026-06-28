import matplotlib.pyplot as plt
a=["MEN","WOMEN","GAY","LESBIAN","BITCH","SIGMA"]
b=(48,23,5,4,19,1)
c=["red","blue","green","yellow","white","black"]
plt.pie(b,labels=a,colors=c,autopct='%.1f%%',startangle=90)
plt.show()
