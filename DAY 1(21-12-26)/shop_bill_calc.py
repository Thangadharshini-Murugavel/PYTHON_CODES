customer_name = input("Enter your name : ")
product_name = input("Enter product name : ")
product_price = float(input("Enter the price : "))
quantity = int(input("Enter the product quantity : "))
discount_percentage = int(input("Enter Discount Percentage : "))

total_price = product_price*quantity

discount_amt = total_price*discount_percentage/100

final_bill = total_price - discount_amt

print("=========================================")
print("          Customer bill details")
print("=========================================")

print(f"Customer Name :{customer_name}\nProduct Name :{product_name}\nProduct Price :{product_price}\nQuantity :{quantity}\nDiscount Percentage: {discount_percentage}")
print(f"Total Price: {total_price}",f"\nDiscount amount: {discount_amt}",f"\nFinal Bill : {final_bill}",sep = "||", end = " ")