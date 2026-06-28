class Product:
    count = 0

    def __init__(self, name, price, stock, code):
        self.name = name
        self.price = price
        self.stock = stock
        self.code = code
        Product.count += 1  #Every time a product is created, count increases.

    def __del__(self):
        Product.count -= 1
 
 #Shows product details.
    def display(self):
        print(self.name, self.price, self.stock, self.code)

#def discount reduces the price by a percentage.
    def discount(self, discount):
        if discount > 0:
            self.price -= self.price * (discount / 100)

#def sold handles stock reduction when items are sold.
    def sold(self, quantity=1):
        if self.stock == 0:
            print("Out of stock")
            return

        if quantity > self.stock:
            print(f"Not enough stock! Short by {quantity - self.stock} units of {self.name}")
            self.stock = 0
            return


        self.stock -= quantity 
        # Stock reduces after sale.
        print(f"Remaining stock: {self.stock}")


#SUBCLASSES

class ElectronicProduct(Product):
    def __init__(self, name, price, stock, code, brand, warranty):
        super().__init__(name, price, stock, code)
        self.brand = brand
        self.warranty = warranty

    def display(self):
        super().display()
        print("Brand:", self.brand, "Warranty:", self.warranty)


class Book(Product): 
    def __init__(self, name, price, stock, code, author, pages):
        super().__init__(name, price, stock, code)
        self.author = author
        self.pages = pages

    def display(self):
        super().display()
        print("Author:", self.author, "Pages:", self.pages)




p1 = ElectronicProduct("iPad", 78000, 10, "IPM2", "Apple", "1 year")
p2 = ElectronicProduct("MacBook", 150000, 5, "MBP5", "Apple", "2 years")
p3 = Book("Earphone Guide", 300, 20, "BK01", "John Doe", 120)

p1.display()
p2.display()
p3.display()

p1.sold(2)
p2.discount(10)

print("Total products:", Product.count)



# DONE BY DAI 
# class Product:
#     Count = 0 
#     def __init__(self,name,price,stock,): # 2 underscores (aka Dunder)
#         self.name = name 
#         self.price = price
#         self.stock = stock
#         Product.Count += 1

#     def __del__(self):
#         Product.Count -= 1
         

#     def display_info(this):
#         print(this.name,this.price,this.stock)
    
#     def discount(self,discount):
#         if not discount < 0:
#             self.price = self.price - self.price* (discount/100)

#     def sold(self,quantity=1):
#             if self.stock == 0 :
#                 print("Out of Stock")
#             if quantity > self.stock:
#                 print(f"Out of stock!, we are in deficit of \
#                     of {quantity - self.stock} {self.name}")
#                 self.stock = 0
#                 return
#             self.stock = self.stock - quantity
#             print("Remaining stock",self.stock)        

# p1 = Product("ipad",78000,10)
# p2 = Product("earphone",300,20)

# class ElectronicProduct(Product):
#     def __init__(self,name,price,stock,brand,warranty):
#         super().__init__(name,price,stock)
#         self.brand = brand 
#         self.warranty = warranty
    
# class Books(Product):
#     def __init__(self,name,price,stock,author,pages):
#         super().__init__(name,price,stock)
#         self.author = author 
#         self.pages = pages

# b = Books("Harry potter",800,4,"JKR",800)
# b.display_info()