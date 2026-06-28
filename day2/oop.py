class product:
    Count = 0

    def __init__(self,name,price,stock,code): # 2 underscores (aka dunder)
        self.name =name
        self.price = price
        self.stock = stock 
        self.code = code
        product.Count +=1
        

    def__del__(self):
       product.count -= 1

    def display_info(self):
          print(self.name,self.price,self.code)

   #def display_info(this):
          #print(this.name,this.price,this.code)

    def discount(self,discount):
        if not dicount <0:
            self.price = self.price - self.price (discount/100)

    def sold(self,quantity=1):
        if self.stock == 0:
            print ("out of stock")
        if quantity > self.stock:
            print(f"out of stock!, we are in deficit of {quantity - self.stock} {self.name}")
            self.stock = 0
            return
        self.stock = self.stock - quantity
        print("remaining stock", self.stock)



p1 = product()
p1.initilizer("ipad", 78000,10,"ipadm2")


p2 = product()
p2.initilizer("macbook", 150000,5,"macm5")
 

p3=product("earphone",300,20,"earphone")
del p3

# p1.sold(2)
# p1.sold(1)

# p2.sold(4)
# p2.sold(3)
 




""" 
macbook 
 5 stcok get descreased to 1. then the 1 cannot be sold beacuse the buyer wants 3 macbooks. 
but we need to be able to sell 1 macbook and show that we are out of stock for remaning 2 macbooks

"""



# print(id(p1.display_info))
# print(id(p2.display_info))


# def discount(price, discount):
#  return price * (1.0 - (discount/100))

# def display_info(name,price,code):
#     print(obj.name,obj.price,obj.code)

# def sold(name,stock):
#     print(name,"has been sold")
#     stock = stock -1 if stock>0 else 0
#     return stock


# print("info about ipad")
# display_info(p1)
# print("stock remaining ", p1.stock)

# #simulare a sale of product 1
# product_stock = sold (p1.name,p1.stock)
# print("stock remaining ", p1.stock)

print(product.Count)


print(dir(p1))