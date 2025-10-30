class Vehicle:
    def __init__(self,model,rental_rate):
        self.model=model
        self.rental_rate=rental_rate

    def Calculate_rental(self, days):
        total =(self.rental_rate * days)
        return total


class Car(Vehicle):
    def __init__(self,model,rental_rate):
        super().__init__(model,rental_rate)


    def calculate_rental(self,days):
        total =(self.rental_rate * days)
        print(f"car model: {self.model},Total rental: {total}")
        return total

class Bike(Vehicle):
    def __init__(self,model,rental_rate):
        super().__init__(model,rental_rate)


    def calculate_rental(self,days):
        total =(self.rental_rate * days)
        print(f"bike model: {self.model},Total rental: {total}")
        return total

class Truck(Vehicle):
    def __init__(self,model,rental_rate):
        super().__init__(model,rental_rate)


    def calculate_rental(self,days):
        total =(self.rental_rate * days)
        print(f"truck model: {self.model},Total rental: {total}")
        return total


if __name__ == '__main__':
    v1=Car("Hyndai",2000)
    v2=Bike("FZ",1000)
    v3=Truck("Yamaha",3000)

print("vehicle rental system")
v1.calculate_rental(3)
v2.calculate_rental(2)
v3.calculate_rental(5)