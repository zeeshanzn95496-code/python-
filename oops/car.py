class Car:
    def __init__(self,model,year,color,for_sale,is_available):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale
        self.is_available=is_available

    def drive(self):
        print(f"you drive the {self.color} {self.model}")


    def stop(self):
        print(f"you stop the {self.color} {self.model}")    

    def describe(self):
        print(f"details:\n{self.model} {self.year} {self.color}")   

    def availabe(self):
        print(f"is available:{self.is_available}")         

        #remaining code is in oops.py