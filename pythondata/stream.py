"""import streamlit as st

st.title("This is my streamlit app")
st.header("Welcome to the Demo App")
st.write("this is a simple built stream app")

#interactive elements
name=st.text_input("what is your name?")
if name:
    st.success(f"Hello, {name}")

#slipper example
age=st.slider("select your Age",1,100,10,20)

st.write("you selected age:",age)
"""

"""import streamlit as st

st.title("Simple calculator")
st.header("this is a build calculator")
st.write("Designed @ Arunkumar Full Stack Developer")

num1=st.number_input("Enter the first number:")
num2=st.number_input("Enter the second number:")

operation=st.selectbox("Choose Operation:",["Add","Substract","Multiply","Division"])

if st.button("Calculate"):
   if operation=="Add":
      result=num1+num2
   elif operation=="Substract":
      result=num1-num2
   elif operation=="Multiply":
      result=num1*num2
   elif operation=="Division":
      result=num1/num2 if num2!=0 else "cannot divide by zero"


st.success(f"The Result is {result}")
    
   
"""

import streamlit as st

st.title("Arunkumar is a Full Stack Devloper")
st.header("Designed by Arunkumar")
st.write("My Skills are Both Frontend and Backend")
st.write("Frontend like HTML,CSS,Javascript,React,Bootstrap.,")
st.write("Backend like Python with Django Webframe work")
st.write("Database like MYSQL")