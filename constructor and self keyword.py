class laptop:
      def __init__(self):
            self.ram=""
            self.processor=""
      def display(self):
            print("ram:",self.ram)
            print("processor:",self.processor)
hp=laptop() 
hp.processor="i5"
hp.ram="8gb" 
dell=laptop()
dell.processor="i7"
dell.ram="16gb"
hp.display()
dell.display()