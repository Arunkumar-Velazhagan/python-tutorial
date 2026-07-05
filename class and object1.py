class goa:
    drink="old mank"
    name="hghf"
    def party(self):
        print("Enjoying the party")
    def beach(self):
        print("Enter the beach")
ramesh=goa()
suresh=goa()
ramesh.party()
suresh.beach()
print(ramesh.name)
print(ramesh.drink)
ramesh.name="ramesh"
suresh.name="suresh"
print(ramesh.name)
print(suresh.name)
ramesh.drink="Yes"
suresh.drink="No"
print(ramesh.name)
print("drink:",ramesh.drink)
print(suresh.name)
print("drink:",suresh.drink)

