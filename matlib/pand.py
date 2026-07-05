"""import pandas as pd

df=pd.read_csv("data.csv")
print(df.head())"""


import pandas as pd

data={
    "Name":["Arunkumar","JaganRaj","Suthise"],
    "Age":[10,20,30],
    "City":["Chennai","Bengaluru","Mumbai"]
}

arun=pd.DataFrame(data)
print(arun.loc[[0,1]])
print()
print(arun)

"""import pandas as pd

df=pd.read_csv("pond.csv")
df["Total"]=df["Price"]*df["Quantity"]

group=df.groupby("Product") [["Total"]].sum().reset_index()
sort=group.sort_values(by="Total",ascending=True)

print("Orders Summary:")
print(sort)"""

"""import pandas as pd 

df=pd.read_csv("data.csv")
print(df)
df.to_csv("output.csv",index=False)
print(df)"""

#joins in sql using pandas format
import pandas as pd

"""Customers=pd.DataFrame({
    "Name":["Arun","Kumar","Jagan"],
    "CustomerId":[1,2,3],
})
Orders=pd.DataFrame({
    "OrderId":[101,102,103,104],
    "CustomerId":[1,3,2,1],
    "Products":["Shirt","Shoes","Pant","Perfume"],
})

result=pd.merge(Customers,Orders,on="CustomerId",how="inner")
print("Orders Summary:")
print(result)
"""
"""import pandas as pd

df=pd.read_csv("nocolumn.csv",header=None,names=["Name","Subject","Marks"])
print(df)
"""
"""import pandas as pd

arun={
    "Tamil":{
     "Arunkumar":98,
     "Sutthise":89,
      "jagan":80
    },
    "English":{
    "Arunkumar":50,
     "Sutthise":60,
      "jagan":80
    },
    "Maths":{
        "Arunkumar":100,
     "Sutthise":100,
      "jagan":100
    },
    "Science":
    {
        "Arunkumar":49,
     "Sutthise":89,
      "jagan":80.00
    },
}
arun=pd.DataFrame(arun)
print(arun.info())"""

"""import pandas as pd

myvar=pd.read_csv("w3.csv")
print(myvar.info())  #this means which datatypes with datas.
print(myvar.head()) #this is top 5 rows.
print(myvar.tail()) #this is a last 5 rows.
print(myvar)
print(myvar.to_string()) #this method using full data."""


import pandas as pd 
df=pd.read_csv("w3.csv")
print(df.corr())

import pandas as pd 
import matplotlib.pyplot as plt


"""df=pd.read_csv("w3.csv")

df.plot()
plt.savefig("w3.png")
plt.show()
"""

import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("data.csv")
df.plot(marker="o")
plt.show()
