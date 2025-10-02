#    import requests
#    apiURL = ("https://jsonplaceholder.typicode.com/users")
#    response = requests.get(apiURL)
#    print(response)
#    
#    
#    class jsonAPIuser:
#        def __init__(self,id ,name,email):
#            self.i  = id 
#            self .n = name 
#            self.e = email 
#        def showUser(self):
#            pass 
#            print(f"user{self.i}-->{self.n}({self.e})")
#        def getemailDomain():
#            email_split = self.e 
#            email_outputt = (email_split.split("@"))
#            print(email_outputt[1])
#    
#    if response.status_code==200:
#        data = response.json()
#        for i in data :
#            print(i)
#    
#    
#    
#    



# class RESTAURANT :
#     def __init__(self,restaurant_name , Menu):
#         self.restaurant_name = restaurant_name
#         self.menu = Menu
#     def showMenu(self):
#         print(f"{self.restaurant_name}menu")
#         for item , price in self.menu.items():
#             print(f"{item}-{price} rupees only")
#     def orderFood(self,item,qty):
#         if item in self.menu:
#             p = self.menu[item]
#             total = p * qty
#             print(f"-----{self.restaurant_name}:")
#             print(f"{item}x{qty}={total} rupees only")
#         else:
#             print(f"{self.restaurant_name}: Item '{item}' not available")
# dominos = RESTAURANT("Dominos",{"pizza":200,"Burger":120,"pasta":150}) 
# KFc=RESTAURANT("kfc",{"fried chicken":250,"Burger":150, "fries":100}) 
# dominos.showMenu() 
# KFc.showMenu()   
# dominos.orderFood("pizza",2)
# dominos.orderFood("fries",1)

# KFc.orderFood("fried chicken",3)
# KFc.orderFood("pizza",1)

# class UBER:
#     def __init__(self,driver_name,car_model,km_per):
#         self.dr = driver_name
#         self.cm = car_model
#         self.km = km_per
#     def showDriver(self):
#         print(f"Driver:{self.dr},car:{self.cm},rate:{self.km}")
#     def calculate_func (self,distance):
#         Fare = self.km * distance
#         print(f"Distance:{distance},Fare : {Fare}")
# obje_1 = UBER("VISHNU","SCROPIO",350)
# obje_1.showDriver()
# obje_1.calculate_func(100)

# obje_2 = UBER("SANDEEP","Skoda",400)
# obje_2.showDriver()
# obje_2.calculate_func(150)

# obje_3 = UBER("DONthula","fortuner",300)
# obje_3.showDriver()
# obje_3.calculate_func(200)


# class product:
#     def __init__(self,product_name,price,stock):
#         self.pn=product_name
#         self.p = price 
#         self.s = stock 
#     def showDetails (self):
#         print(f"{self.pn}--{self.p},stock:{self.s}")
#     def by_product(self,qty):
#         if qty<=self.s :
#             print(self.p*qty)
#         else:
#             print("OUT OF STOCK")
# obj_1 = product("laptop",49000,15)
# obj_1.showDetails()
# obj_1.by_product(2)

# obj_1 = product("mobile",25000,12)
# obj_1.showDetails()
# obj_1.by_product(1)

# obj_1 = product("shoes",4000,10)
# obj_1.showDetails()
# obj_1.by_product(25)




# import requests
# apiurl= ("https://jsonplaceholder.typicode.com/users")
# response = requests.get(apiurl)
# print(response)
# class USER :
#     def __init__(self,id,name,email):
#         self.id = id 
#         self.name = name 
#         self.email= email 
#     def showUSER(self):
#         print(f"user# {self.id}-->{self.name}({self.email})")
#     def getEmailDomain(self):
#         return self.email.split("@")[1]
# if response.status_code==200:
#     data = response.json()
#     for i in data[:5]:
#         id=i["id"]
#         name=i["name"]
#         email=i["email"]
#         obj_1 = USER(id,name,email)
#         #obj_1.showUSER()
#         print(obj_1.getEmailDomain())


# import requests
# apiurl= ("https://jsonplaceholder.typicode.com/posts")
# response = requests.get(apiurl)
# print(response)
# class post :
#     def __init__(self,userId,id,title,body):
#         self.uid = userId
#         self.id = id 
#         self.t = title
#         self.b= body 
#     def showsummary(self):
#         print(f"post#{self.id}---> {self.t}[:20]")
#     def getWordCount(self):
#         count = 1
#         # for i in self.b:
#         #     if i==" ":
#         #         count+=1
#         # print(count)
#         print(len(self.b.split(" ")))
# if response.status_code==200:
#     data = response.json()
#     for i in data[:3]:
#         userId =i["userId"]
#         id=i["id"]
#         title=i["title"]
#         body=i["body"]
#         obj_1 = post(userId,id,title,body)
#         obj_1.showsummary()
#         obj_1.getWordCount()



# import requests 
# apiURL = ("https://dummyjson.com/products")
# response = request.get(apiURL)
# print(response)
# class product :
#     def __init__(self,id,title,price,stock):
#         self.id = id 
#         self.t = title
#         self.price = price 
#         self.stock = stock 
#     def showDetails(self):
#         print(f"{self.t}(rs{self.price}--->stock:({self.stock}))")
#     def by_product(self,qty):
        
#         if qty <= self.stock :
#             print("stock is available")
#             self.stock-=qty
#         else:
#             print("out of stock")
# if response.status_code ==200:
#     data  = response.json()
#     product_data = data["products"]
#     product_list = []
#     for i in product_data:
        


# class cart :
#     A = 0 
#     B = 100 
#     def __init__(self):
#         self.items = {}
#     def add_items (self,item_name,qty):
#         self.items[item_name] = qty 
#     def display_items(self):
#         print(self.items)
# a = cart()
# a.add_items("",4)
# a.display_items()
#print(a)

#-------- inheritance------------

# class product :
#     def __init__(self,name,price,deal_price,ratings):
#         self.name = name 
#         self.price = price
#         self.deal_price= deal_price
#         self.ratings = ratings
#         self.you_save = price - deal_price

#     def display_product_details(self):
#         print("product Name : {}".format(self.name))
#         print("price : {}".format(self.price))
#         print("deal-price : {}".format(self.deal_price))
#         print("ratings :{}".format(self.ratings))
#         print("you_save: {}".format(self.you_save))

#     def get_deal_price(self):
#         return self.deal_price

# class  Electronics_item(product):
#     def set_warranty(self,warrant_in_months):
#         self.warrant_in_months = warrant_in_months

#     def get_warranty(self):
#         return self.warrant_in_months
#     def display_electronic_product_details(self):
#         self.display_product_details()
#         print("Warrant_in_months:{}".format(self.warrant_in_months))
        
# class groceries(product):
#     def set_expire_date(self,expire_date):
#         self.expire_date = expire_date
#     def get_expire_date(self):
#         return self.expire_date
#     def display_groceries_product_details(self):
#         self.display_product_details()
#         print("Expire Date:{}".format(self.expire_date))



# class ORDER:
#     def __init__(self,delivery_speed,delivery_address):
#         self.ITEM_IN_CART = []
#         self.delivery_speed = delivery_speed 
#         self.delivery_address = delivery_address
#     def add_items (self,product,qty):
#         self.ITEM_IN_CART.append((product,qty))



#     def display_ORDER_details(self):
#         for product , qty in self.ITEM_IN_CART:
#             product.display_product_details
#             print("QUANTITY:{}".format(qty))

#     def get_total_bill(self):
#         total_bill = 0 
#         for product , qty in self.ITEM_IN_CART:
#             price = product.get_deal_price() * qty
#             total_bill+=price
#         print("TOTAL_BILL :{}".format(total_bill))
#         return total_bill

    
# e_item =Electronics_item("camera",60000,50000,4.5)
# e_item.set_warranty(2)

# g_item = groceries("milk",40,35,3.8)
# g_item.set_expire_date("2025")

# MY_order = ORDER("primary_delivery","GUJARATH")
# MY_order.add_items("camera",1)
# MY_order.add_items("milk",2)
# MY_order.display_ORDER_details()
# MY_order.get_total_bill()


# p = product("TV",50000,35000,4.2)
# p.get_warranty()


# g_item=groceries("sugar",2000,1500,3.5)
# g_item.display_product_details()


# single inheritance

#Question 1 Zepto – Grocery Delivery                              

# class order:
#     def __init__(self,order_id,items,amount):
#         self.order_id = order_id
#         self.items = items
#         self.amount = amount 
#     def show_order(self):
#         tax = 50 
#         print("order_name{}:".format(self.order_id))
#         print("items{}:".format(self.items))
#         print("amount{}:".format(self.amount))
#         print("tax:{}".format(tax))
#         print(f"total_details:rs{self.amount + tax}")
# class delivery(order):
#     def __init__(self, order_id, items, amount,status):
#         super().__init__(order_id, items, amount)
#         self.status = status
#     def show_delivery(self):
#         super().show_order()
#         print("delivery_status{}:".format(self.status))
# order_obj = delivery(100,["CHICKEN RICE","VEG RICE"],520,"out of delivery")
# order_obj.show_delivery()




#question 2 (Amazon – E-commerce  )
# class product :
#     def __init__(self,name,price,category):
#         self.name = name 
#         self.price = price 
#         self.category = category
#     def show_product(self):
#         platforn = "AMAZON"
#         print("name {}:".format(self.name))
#         print("price{}:".format(self.price))
#         print("category {}:".format(self.category))
#         print("platform {}:".format(platforn))
# class DiscountProduct(product):
#     def show_discount (self,discount_percentage):
#         super().show_product()
#         final_discount = self.price - (self.price * discount_percentage/100)
#         print("discount {}:".format(discount_percentage))
#         print("final_price{}:".format(final_discount))
# object = DiscountProduct("refridgerator",20000,"gadget")
# object.show_discount(10)

# import types
# class vehicles :
#     def __init__(self , name , speed):
#         self.name = name 
#         self.speed = speed 
#     def details(Self):
#         print(f"Name:{self.name} speed:{Self.speed}")
# def millage_details(self):
#     print("Millage is 100")

# c1 = vehicles("AUDI", 200)
# c2=vehicles("skoda",500)
# c1.millage_details = types.MethodType(millage,c1)
# c1.millage_details()
# c2.millage_details()
# del c1.millage_details()        









        


            




         



        
    

        
    




        
    
    

        