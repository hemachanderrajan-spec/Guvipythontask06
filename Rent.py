class Vehicle:
    def __init__(self,model,rental_rate):
        self.model=model
        self.rental_rate=rental_rate


    def Calculate_rental(self, days):
        total =(self.rental_rate * days)
        return total


class Car(Vehicle):
    def __init__(self,model,rental_rate,type):
        super().__init__(model,rental_rate)
        self.type=type


    def calculate_rental(self,days):
        if self.type=="AC car":
            extra_charge=1000
        else:
            extra_charge=0

        total =(self.rental_rate + extra_charge)* days
        print(f"car model: {self.model},Total rental: Rs.{total}")
        return total

class Bike(Vehicle):
    def __init__(self,model,rental_rate,helmet_charge=70):
        super().__init__(model,rental_rate)
        self.helmet_charge=helmet_charge


    def calculate_rental(self,days):
        total =(self.rental_rate * days) + self.helmet_charge
        print(f"bike model: {self.model},Total rental: Rs.{total}")
        return total

class Truck(Vehicle):
    def __init__(self,model,rental_rate,load_capacity=100):
        super().__init__(model,rental_rate)
        self.load_capacity=load_capacity


    def calculate_rental(self,days):
        total =(self.rental_rate * days) + self.load_capacity
        print(f"truck model: {self.model},Total rental: Rs.{total}")
        return total


if __name__ == '__main__':
    v1=Car("Hyndai",2000,type="AC car")
    v2=Bike("FZ",1000,helmet_charge=70)
    v3=Truck("Yamaha",3000,load_capacity=100)

print("---vehicle rental system---")
v1.calculate_rental(3)
v2.calculate_rental(2)
v3.calculate_rental(5)