"""#This is a file write
file=open("file.txt","w")
file.write("I am Arunkumar!\n")
file.write("I am from chetpet\n")
file.close()

#This is a file read
file=open("file.txt","r")
content=file.read()
print(content)
file.close()

#This is a file append
file=open("file.txt","a")
file.write("wow excellent!!\n")
file.close()

#with open using file handling
with open("file.txt","r") as file:
    for line in file:
        print(line.strip())

#with open using file append
feedback=input("Enter your feedback:")
with open("file.txt","a") as log:
    log.write(feedback +"\n")
    print("Thanks for your Feedback")
    """

"""with open("file.txt") as file:
    for _ in range(2):
        print(file.readline())

"""

# multiple file using file handling
with open("inputfile.csv","r") as infile,  open("output_file.csv","w") as outfile:
    for line in infile:
         print(line.strip())
         outfile.write(line)


#particularly choose index 
import csv
with open("inputfile.csv","r") as file:
     reader=csv.DictReader(file)
     for row in reader:
          print(row["age"])


