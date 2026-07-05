fav_movies=["bigil","jananayan","leo","jilla","theri"]
fav_food=["Biriyani","idly","parotta","dosai"]
location=["home","work","Airport","Tiruvannamalai"]
print("my favorite movies:",fav_movies)

fav_movies.append("bairava")
print(fav_movies)

fav_movies.insert(0,"goat")
print(fav_movies)

fav_movies.remove("goat")
print(fav_movies)

fav_movies.pop()
print(fav_movies)

fav_movies.reverse()
print(fav_movies)

print("count:",fav_movies.count("bigil"))


#list slicing
print("top 2 songs:",fav_movies[2:4])
print("Last 2 dishes:",fav_food[-2:])

#list iteration
for food in fav_food:
    print(food)

for movies in fav_movies:
    print(movies)

for locate in location:
    print(locate)


#Tuples in python
trip=("chennai","bangalore","hydrabed","mumbai","pune","pune")
print(trip)

print(trip.count("bangalore"))

print(trip.index("chennai"))


fruits={"mango","strawberry","banana","gauva","graph"}
fruits1={"mango","banana","apple"}
 
print(fruits.union(fruits1))
print(fruits.intersection(fruits1))
print(fruits.difference(fruits1))

fruits.add("potato")
print(fruits)

fruits.remove("gauva")
print(fruits)

my_set={1,2,3,4,5,6,7,8,9}
print(my_set)
my_set.remove(9)
my_set.add(99)
print(my_set)

#Dictionary in python
student_details={
      "App_no":12345,
      "Roll_no":22312056,
      "Department":"BCA",
      "Branch":"General",
      "Shift":"First Shift",
      "Location":"Chennai",
      "State":"Tamil Nadu"
}

print(student_details.keys())
print(student_details.values())
print(student_details.get("State"))

for key,value in student_details.items():
    print(f"{key} : {value}")

student_details.update({"Country":"India"})
print(student_details)

for key,value in student_details.items():
    print(f"{key} : {value}")

student_details.pop("Shift")
print(student_details)

# address=[
#     {
#         "trip_id":1,
#         "name":"Arunkumar",
#         "contact":63909,
#         "pincode":606807
#     },
#     {
#         "trip_id":2,
#         "name":"kumar",
#         "contact":63910,
#         "pincode":606807
#     },
#     {
#         "trip_id":3
#         "name":"Jagan",
#         "contact":63202,
#         "pincode":606807
#     }

# ]
# print(address)