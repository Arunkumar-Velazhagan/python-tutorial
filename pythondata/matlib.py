import matplotlib.pyplot as plt

import csv

month=[]
salary=[]

with open("data.csv","r") as file:
    reader=csv.DictReader(file)
    for row in reader:
        month.append[row["month"]]
        salary.append[row["salary"]]
    

plt.plot(month,salary)
plt.title("Month salary report")
plt.xlabel("months")
plt.ylabel("salary")
plt.show()