class Product:
    count = 0

    def __init__(self, name, price):
        self.name = name
        self.price = price
        Product.count += 1
    
    def get_info(self):
        print(f"price of {self.name} is Rs. {self.price}")

    def get_count(cls):
        print(f"total products in store = {cls.count}")

    @staticmethod
    def cal_discount(price, discount):
        print(f"discounted price = {price - (price * discount/100)}")

p1 = Product("phone",70000)
p1 = Product("laptop",100000)

p1.cal_discount(p1.price, 12)