from dataclasses import dataclass

@dataclass()
class House: 
    house_name :str
    price: float 
    address : str 
    color : str 
    furnished : bool 

    def get_data(self):
        return f'House name:{self.house_name} ,Price :: {self.price} , Address :::{self.address}, Color ::{self.color} , Furnished :::{self.furnished}'


house1 = House('God is Good' , 12345.76 , '419, Joe street, lagos' , 'green' , 'true')
print(house1.get_data())
house2 = House('Greatest' , 23456.90 , '41, Paul street, lagos' , 'yellow' , 'false')
print(house2.get_data())
house3 = House('Humility' , 34565.97 , '47, James street, lagos' , 'white' , 'true')
print(house3.get_data())