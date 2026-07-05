class phone():
    def __init__(self,brand,model,year,chargetype):
        self.brand=brand
        self.model=model
        self.year=year
        self.chargetype=chargetype
    def display(self):
        print("brand:",self.brand)  
        print("model:",self.model)  
        print("year:",self.year)
        print("chargetype:",self.chargetype)
vivo=phone("mi","10 prime","2022","c")
vivo.display()        

        