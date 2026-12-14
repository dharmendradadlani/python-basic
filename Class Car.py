class car:
    
        # Class attribute (shared by all cars)
        wheels=4
        # Constructor (used to create objects)
        def __init__(self, brand, model):
            
                self.brand=brand,   # Instance attribute
                self.model=model,   # Instance attribute

            

        # Method (action)
        def display_info(self):
               print(f"{self.brand} {self.model} has {self.wheels} wheels.")



# Creating an object of class Car
my_car=car("Toyota","Corolla")

# Calling a method
my_car.display_info()
