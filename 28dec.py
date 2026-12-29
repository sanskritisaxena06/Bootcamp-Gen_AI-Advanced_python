# Bank Withdrawal System
balance = 10000

print("Welcome to Bank")
print("Your balance is:", balance)

try:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Amount should not be zero or negative")

    if amount > balance:
        raise ValueError("Do not have sufficient balance")

    balance = balance - amount
    print("Withdrawal successful")
    print("Remaining balance:", balance)

except ValueError as e:
    print("Error:", e)