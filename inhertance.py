class product :
    def __init__(self,name,price,deal_price,ratings):
        self.name = name 
        self.price = price
        self.deal_price= deal_price
        self.ratings = ratings
        self.you_save = price - deal_price

    def display_product_details(self):
        print("product Name : {}".format(self.name))
        print("price : {}".format(self.price))
        print("deal-price : {}".format(self.deal_price))
        print("ratings :{}".format(self.ratings))
        print("you_save: {}".format(self.you_save))
        
    def get_deal_price(self):
        return self.deal_price

class  Electronics_item(product):
    def __init__(self,name,price,deal_price,ratings,warrant_in_months):
        super().__init__(name,price,deal_price,ratings)
        self.warrant_in_months  = warrant_in_months
    def display_product_details(self):
        super().display_product_details()
        print("Warrant_in_months:{}".format(self.warrant_in_months))
        
class groceries(product):
    def __init__(self, name, price, deal_price, ratings,expire_date):
        super().__init__(name, price, deal_price, ratings)
        self.expire_date = expire_date
    def display_product_details(self):
        super().display_product_details()
        print("Expire Date:{}".format(self.expire_date))

class ORDER:
    def __init__(self,delivery_speed,delivery_address):
        self.ITEM_IN_CART = []
        self.delivery_speed = delivery_speed 
        self.delivery_address = delivery_address

    def add_items (self,product,qty):
        self.ITEM_IN_CART.append((product,qty))

    def display_order_details(self):
        for (product , qty )in self.ITEM_IN_CART:
            product.display_product_details()
            print("QUANTITY:{}".format(qty))
            print("")

    def get_total_bill(self):
        total_bill = 0 
        for product , qty in self.ITEM_IN_CART:
            price = product.get_deal_price() * qty
            total_bill+=price
        print("TOTAL_BILL :{}".format(total_bill))
        
        

    
e_item =Electronics_item("camera",60000,50000,4.5,2)
#e_item.set_warranty(2)

g_item = groceries("milk",40,35,3.8,2025)
#g_item.set_expire_date("2025")

MY_order = ORDER("primary_delivery","GUJARATH")
MY_order.add_items(e_item,1)
MY_order.add_items(g_item,2)
MY_order.display_order_details()
MY_order.get_total_bill()