products = [ 
{"id": 1, "name": "Laptop", "price": 45000}, 
{"id": 2, "name": "Smartphone", "price": 15000}, 
{"id": 3, "name": "Headphones", "price": 2000}, 
{"id": 4, "name": "Keyboard", "price": 1200}, 
{"id": 5, "name": "Mouse", "price": 800}, 
{"id": 6, "name": "Charger", "price": 500}, 
{"id": 7, "name": "USB Cable", "price": 300}, 
{"id": 8, "name": "Backpack", "price": 2500} 
] 
cart = []
def view_products():
    print(f"{'ID'}  {'NAME'}        {'PRICE'}")
    for i in products:
        print(f"{i['id']}   {i['name']}      {i['price']}")
    
def add_to_cart():
    if len(cart) >=8:
        print("you can add only max 8 items only")
        return
    product_id = int(input("Enter your ID: "))
    quantity = int(input("Enter quantity: "))
    if quantity <= 0 :
        print('Quantity must be 1')
        return 
    product =None
    for i in products:
        if i['id'] == product_id:
            product = i 
            break 
    else:
        print("product not found")
    for j in cart:
        if j ['id'] == product_id:
            j['quantity']+=quantity
            print(f"{product['name']} quantity updated to {j['quantity']} in cart.")
            return
    if len(cart)<8:
        cart.append({
            "id":product['id'],
            "name":product['name'],
            "price":product['price'],
            "quantity":quantity
            
            })
        
        print(f"{product['name']} added to cart suceessfully.")

    else:
        print("cannot add more items .cart limit succesfully")
    

def view_cart():
    if len(cart) == 0 :
        print("\nYour cart is empty")
        return 
    print(f"{'Name'}        {'price'}       {'Quantity'}    {'subtotal'}")
    total = 0 
    for i in cart:
        subtotal = i['price']*i['quantity']
        total +=subtotal
        print(f"{i['name']}     {i['price']}    {i['quantity']}{subtotal}")
        print(f"{'Total Amount:'}{total}")
def update_cart():
    if len(cart) == 0 :
        print("Your cart is empty .Nothing to update")
        return 
    product_id = int(input("Enter product ID to update: "))
    new_quantity =int(input("Enter your quantity: "))
    if new_quantity < 0 :
        print("quantity cannot be negative")
        return 
    for i in cart:
        if i['id'] == product_id:
            if new_quantity == 0:
                cart.remove(i)
                print(f"{i['name']} remove from cart")
            else:
                i['quantity'] = new_quantity
                print(f"{i['name']}quantity updated to {new_quantity}")
                return
    else:
        print("product not found in cart")

def remove_from_cart():
    if len(cart) == 0 :
        print(" Your cart is empty")
        return
    product_id = int(input("Enter product Id to remove: "))
    for i in cart:
        if i['id'] == product_id:
            cart.remove(i)
            print(f"{i['name']} has been removed from your cart")
            return
    else:
        print("product not found in cart")

def checkout():
    if len(cart) == 0 :
        print("your cart is empty")
        return
    print(f"{'name'}    {'price'}   {'quantity'}    {'subtotal'}") 
    total = 0 
    for i in cart:
        subtotal = i['price']*i['quantity']
        total +=subtotal 
        print(f"{i['name']} {i['price']}    {i['quantity']} {subtotal}")
        print(f"{'Total Amount':}{total}")
        cart.clear()
        print("Thank you for shopping with us cleared")
def Exit():
    pass 

while True :
    print(f"======Shopping Cart======")
    print("1. view Products")
    print("2. Add to cart")
    print("3. view Cart")
    print("4. update cart")
    print("5. Remove from cart")
    print("6. checkout")
    print("7.Exit")

    choice = input("Enter Your Choice: ")
    if choice == "1":
        view_products()
    elif choice =="2":
        add_to_cart()
    elif choice == "3":
        view_cart()
    elif choice == " 4":
        update_cart()
    elif choice == "5":
        remove_from_cart()
    elif choice == "6":
        checkout()
    elif checkout=="7":
        print("Exiting....Thank you!")
        break 
    else:
        print("Invalid Choice....Please try again!(1-6)")

       

        