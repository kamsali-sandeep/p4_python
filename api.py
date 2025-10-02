# number = "sandeep"
# length = len(number)
# n = length -1 
# reverse = ''
# for i in range(n,-1,-1):
#     reverse+=number[i]
# print(reverse)

# Print even numbers from 1 to 20
# for num in range(1, 21):
#     if num % 2 == 0:
#         print(num)
# 

# class zeptoProductCard:
#     def __init__(self):
#         print("HELLO")
#     def show(self):
#         print("show Card")
#    
import requests  
api_url = "https://fakestoreapi.com/products"
response = requests.get(api_url)
class fakestoreapi:
    def __init__(self,t,i,p):
        self.title = t
        self.image = i
        self.price = p 
    def productdetails(self):
        return f"Title: {self.title}, Image: {self.image}, Price: {self.price}"
if response.status_code == 200: 
    data = response.json()
    for i in data: 
        title=i['title']
        image=i['image']    
        price=i['price'] 
        abc = fakestoreapi(title,image,price)
        # abc.productdetails()
        print(abc.productdetails()) 