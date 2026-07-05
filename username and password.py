s_username="arun"
s_password="123"
username=input("Enter a username:")
password=input("enter a password:")
def validate():
    if(s_username==username and s_password==password):
       print("it is a true")
    else:
        print("wrong password")   
validate()        