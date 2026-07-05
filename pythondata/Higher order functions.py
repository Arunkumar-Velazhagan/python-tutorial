"""Higher Order functions is a function that either""
It takes another funtion as a argument, retruns as is ts output.
it is used to make code more flexible,resuable, and dynamic"""

"""def build_email(username,provider):
    if provider=="gmail":
      return f"{username}@gmail.com"
    elif provider=="ymail":
       return f"{username}@ymail.com"
    elif provider=="hotmail":
       return f"{username}@hotmail.com"
    else:
        return f"{username}@example.com"

print(build_email("Arun","gmail"))
print(build_email("Kumar","ymail"))
print(build_email("velu","hotmail"))
print(build_email("rathika","unknown"))

#one function using another function
def gmail_email(username,domain="gmail.com"):
   return f"{username}@{domain}"
def ymail_email(username,domain="ymail.com"):
   return f"{username}@{domain}"
def hotmail_email(username,domain="hotmail.com"):
   return f"{username}@{domain}"

def build_email(username,email_func):
     return(email_func(username))

print(build_email("Arunkumar",gmail_email))
print(build_email("velazhagan",ymail_email))
print(build_email("radhika",hotmail_email))
"""

def email_build(domain):
    def build_email(username):
       return f"{username}@{domain}"
    return(build_email)

gmail=email_build("gmail.com")
ymail=email_build("ymail.com")
hotmail=email_build("hotmail.com")

print(gmail("Arunkumar"))
print(ymail("velazhagan"))
print(hotmail("Radhika"))

username="root"
password="@gmail.com"
def arun():
    print("hello arun  can you use root username",username,password)
def suthise():
    print("hello suthise can you use root username",username,password)
arun()


#pure and impure function
total=0
def add(amount):
    global total
    total=total+amount
    print("Hello",total)
def test(amount):
    print("I am from arun",total)
test(0) 
add(2)


