loan_amount = float(input("Enter the Loan Amount:"))
annual_interest_rate = float(input("Enter the Annual Interest Rate:"))
loan_tenure = int(input("Enter the tenure in years:"))

print(f"Loan Amount: ₹{loan_amount:.2f}")
print(F"Annual Interest Rate: {annual_interest_rate}%")
print(f"Loan Tenure: {loan_tenure} years")

monthly_interest_rate = annual_interest_rate / 12 / 100

number_of_months = loan_tenure * 12

emi = (loan_amount * monthly_interest_rate * (( 1 + monthly_interest_rate) ** number_of_months)) / (((1 + monthly_interest_rate) ** number_of_months) - 1)

print(f"The EMI amount to be paid is ₹{emi:.2f}")