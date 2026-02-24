print("Welcome to our store!")
print("Today we are offering special discount prices on:")
print("1kg rice 70/-, \n1kg sugar 35/-, \n1kg oil 189/-, \nikg of almonds = 500/-")
print("You can get some special discounts based on your total bill.")

# Properties for items
prices = {
"rice": 70,
"sugar": 35,
"oil": 109,
"almonds": 500
}

#Initialize total cost
total = 0

#Get the number of products user wants to buy
X =int(input("How many different products do you want to buy? "))

#Loop through each product
for i in range(x):

  item= input("Select product (rice, sugar, oil, almonds): ").lower()

if item in prices:
   quantity= int(input("Enter quantity of (item) in kg/litres: "))
cost= prices[item]* quantity

total += cost

print(f"(item.capitalize()): (quantity) kg/litres (cost)/-")

else:

    print("Sorry, {item} is not available in this offer.")
    print("\nTotal = ", total)