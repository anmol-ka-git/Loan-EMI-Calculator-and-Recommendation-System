import math

# Inputs
P = float(input("Enter Loan Amount: "))
annual_rate = float(input("Enter Annual Interest Rate (%): "))
years = int(input("Enter Loan Tenure (years): "))

# Convert values
r = annual_rate / (12 * 100)   # monthly interest converts yearly % → monthly decimal
n = years * 12                 # total months

# EMI calculation
EMI = (P * r * (1 + r)**n) / ((1 + r)**n - 1)   #(1+r)**n  --->compound interest effect

balance = P

print("\n--- Payment Schedule ---")
print("Month | EMI | Interest | Principal | Remaining Balance")

for month in range(1, n + 1):
    interest = balance * r
    principal = EMI - interest
    balance -= principal

    print(f"{month} | {round(EMI,2)} | {round(interest,2)} | {round(principal,2)} | {round(balance,2)}")
balance = max(balance, 0)

# Total payment
total_payment = EMI * n
total_interest = total_payment - P

# Output
print("\n--- Loan Details ---")
print(f"Monthly EMI: ₹{round(EMI, 2)}")
print(f"Total Payment: ₹{round(total_payment, 2)}")
print(f"Total Interest: ₹{round(total_interest, 2)}")

print("\n--- Compare Two Loans ---")

# Loan A
print("\nEnter details for Loan A")
P1 = float(input("Loan Amount: "))
rate1 = float(input("Interest Rate (%): "))
years1 = int(input("Tenure (years): "))

r1 = rate1 / (12 * 100)
n1 = years1 * 12

EMI1 = (P1 * r1 * (1 + r1)**n1) / ((1 + r1)**n1 - 1)
total1 = EMI1 * n1
interest1 = total1 - P1

# Loan B
print("\nEnter details for Loan B")
P2 = float(input("Loan Amount: "))
rate2 = float(input("Interest Rate (%): "))
years2 = int(input("Tenure (years): "))

r2 = rate2 / (12 * 100)
n2 = years2 * 12

EMI2 = (P2 * r2 * (1 + r2)**n2) / ((1 + r2)**n2 - 1)
total2 = EMI2 * n2
interest2 = total2 - P2

# Results
print("\n--- Comparison Result ---")

print(f"\nLoan A EMI: ₹{round(EMI1,2)} | Total Interest: ₹{round(interest1,2)}")
print(f"Loan B EMI: ₹{round(EMI2,2)} | Total Interest: ₹{round(interest2,2)}")

# Recommendation
if interest1 < interest2:
    print("\n✅ Loan A is better (less total interest)")
elif interest2 < interest1:
    print("\n✅ Loan B is better (less total interest)")
else:
    print("\n⚖️ Both loans are equal")

print("\n💡 Insight:")
if EMI1 < EMI2:
    print("Loan A has lower EMI (more affordable monthly)")
elif EMI2 < EMI1:
    print("Loan B has lower EMI (more affordable monthly)")    