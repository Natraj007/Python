bill_amount = float(input("Enter your Bill Amount: "))
tip_percentage = float(input("Enter your Tip Percentage: "))

print(f"Bill Amount: ₹{bill_amount:.2f}")
print(f"Tip Percentage: {tip_percentage:.2f}%")

tip_amount = (bill_amount*tip_percentage)/100
print(f"Tip Amount: ₹{tip_amount:.2f}")

total_bill = bill_amount + tip_amount
print(f"Your total bill to be paid is ₹{total_bill:.2f}")