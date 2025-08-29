class Computer:
    def __init__(self):
        self.__maxprice = 750
    def display_specs(self):
        print(f"selling price: {self.__maxprice}")
    def setMax_price(self, price):
        self.__maxprice = price
c = Computer()
c.display_specs()
c.__maxprice = 1000
c.display_specs()
c.setMax_price(1000)
c.display_specs()
        
