cart=[]
        #different values which contain in dictionary
store_of_items = {
    "sugar": 25000,
    "clothes": 30000,
    "soussage": 2000,
    "banana": 5000,
    "vegetables": 4000,
    "rice": 120000,
    "flour": 22000,
    "fruits": 2000
}
cart = []
#adding function
def add_item():
    for item, price in store_of_items.items():
        print(f"{item} - {price}")

    choice = input("enter your selection to add in your cart: ").lower()

    if choice in store_of_items:
        price = store_of_items[choice]  
        
        cart.append({"name": choice, "price": price})
        print("Item added successfully in the cart")
    else:
        print("items not in dictionary")

# showing items in the  cart
def show_cart_items():
    if len(cart) == 0:
        print("Cart is empty")
        return

    for i, item in enumerate(cart, start=1):
        print(f"{i}. {item['name']} - {item['price']}")
    print()

# Function to calculate total price
def total_price():
    total = sum(item["price"] for item in cart)
    print("Total price is:", total)

# Function to remove item
def remove_item():
    show_cart_items()
    
    if len(cart) == 0:
        return   

    item_to_remove= int(input("Enter item number to remove: "))
    
    if 1 <=item_to_remove <= len(cart):
        cart.pop(item_to_remove - 1)
        print("Item removed successfully")
    else:
        print("Invalid number")

for item in cart:
    if item["name"] == item_to_remove:
        cart.remove(item)
        print(f"{item_to_remove}, removed successfully")
    else:
     print("item not found in cart")
            
    
    

while True:
    print("shopping items")
    print("1. Add Item")
    print("2. Show Cart")
    print("3. Total Price")
    print("4. Remove Item")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_item()
    elif choice == "2":
        show_cart_items()
    elif choice == "3":
        total_price()
    elif choice == "4":
        remove_item()
    elif choice == "5":
        print("Thank you for shopping!")
        break
    else:
        print("Invalid choice\n")