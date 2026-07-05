#strings in python 
topper_name="Arunkumar"
print(topper_name.lower())
print(topper_name.upper())
print(topper_name.capitalize())

mobile_num="6380791132"
current_use=mobile_num[:2]+"******"+mobile_num[-2:]
print(current_use)

song="Naa ready"
artist="vijay"
changed=(f"{song.title()} - {artist.title()}")
print(changed)
"""
location="tiruvannamalai" 
fixed_location=location.replace(_old:" ",_new:"Chetpet")
print(fixed_location)
"""

message="your uber booking id: UB12345.please keep it"
change_message=message.split(":")[1].split(".")[0].strip()
print(change_message)

arun_details="arun goes to school everyday"
if "goes" in arun_details:
  print("i buy a chocolate")

feedback="while i am watching a movie and they are playing football"
print(feedback.find("am"))

location="   airport   "
print(location.strip())

word1="arun is son of velazhagan and jagan is son of muthu"
changed=word1.split()
print(changed)