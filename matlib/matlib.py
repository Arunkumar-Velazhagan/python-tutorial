"""import matplotlib.pyplot as plt

import csv

month=[]
salary=[]

with open("data.csv","r") as file:
    reader=csv.DictReader(file)
    for row in reader:
        month.append(row["month"])
        salary.append(row["salary"])
    

plt.plot(month,salary,marker="o")
plt.title("Month salary report")
plt.xlabel("months")
plt.ylabel("salary") 
plt.show()"""

import matplotlib.pyplot as plt

x=["Apple","Mango","Banana"]
y=[60,30,10]
color=["Red","Yellow","Yellow"]

plt.bar(x,y,color=color)
plt.xlabel("Products")
plt.ylabel("Price")
plt.savefig("myfruits.png")
plt.show()