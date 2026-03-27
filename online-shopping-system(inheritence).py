class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def display_info(self):
        print('Product name:',self.name)
        print('Product price:',self.price)
class Clothing(Product):
    def __init__(self,name,price,size,brand):
        super().__init__(name,price)
        self.size=size
        self.brand=brand
    def display_info(self):
        print('Clothing product')
        super().display_info()
        print('Size:',self.size)
        print('Brand:',self.brand)
    def discount(self,percent):
        self.price=self.price-(self.price*percent/100)
        print('Updated price:',self.price)
class Electronics(Product):
    def __init__(self,name,price,warranty,battery_life):
        super().__init__(name,price)
        self.warranty=warranty
        self.battery_life=battery_life
    def display_info(self):
        print('Electronics product')
        super().display_info()
        print('Warranty:',self.warranty)
        print('Battery life:',self.battery_life)
    def check_warranty(self):
        if self.warranty>=2:
            print('Good warranty')
        else:
            print('Low warranty')
c1=Clothing('Kurti',320,'S','Lehriya fashion')
e1=Electronics('Laptop',30000,1,'4hrs')
c1.display_info()
c1.discount(5)
e1.display_info()
e1.check_warranty()