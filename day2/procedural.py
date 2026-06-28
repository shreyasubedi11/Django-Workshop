# this file contains code for a product  managaement system using procedures

product_name ="ipad"
product_price =78000
product_code = "ipadm2"
product_stock = 10

product2_name = "ipod"
product2_price = 79000
product2_code = "ipod2"
product_stock = 12


def discount(price, discount):
    return price * (1.0 - (discount/100))

def display_info(name,price,code):
    print(name,price,code)

def sold(name,stock):
    print(name,"has been sold")
    stock = stock -1 if stock>0 else 0
    return stock


print("info about ipad")
display_info(product_name,product_price,product_code)
print("stock remaining ", product_stock)

#simulare a sale of product 1
product_stock = sold (product_name,product_stock)
print("stock remaining ", product_stock)

