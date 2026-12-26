# Difficulty level : Intermediate 
# Conditional Exercises

## 1. Electricity Bill Calculator
unit = int(input("Enter the number of units consumed : "))
amt =0
if unit <0:
    print("INVALID")
else:
    if unit <=100 : 
        amt = 2 * unit
    elif unit <=200 :
        amt = ((unit*2) + (unit-100)*3)
    elif unit <=300 : 
        amt = ((100*2)+(100*3)+(unit-200)*5)
    else:
        amt=((100*2)+(100*3)+(100*5)+(unit-300)*7)
print("The electricity bill amount is : ", amt)

## Student Grade and Eligibility Checker

m1 = int(input("Enter Subject 1 marks: "))
m2 = int(input("Enter Subject 2 marks: "))
m3 = int(input("Enter Subject 3 marks: "))
m4 = int(input("Enter Subject 4 marks: "))
m5 = int(input("Enter Subject 5 marks: "))

average = (m1 + m2 + m3 + m4 + m5) / 5

if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
else:
    grade = "D"

print("Average:", average)
print("Grade:", grade)

##ATM Withdrawal System

balance = 10000

print("Available Balance: Rs.", balance)

amount = int(input("Enter withdrawal amount: "))

if amount <= 0:
    print("Invalid withdrawal amount")

elif amount % 100 != 0:
    print("Amount must be a multiple of 100")

elif amount > balance:
    print("Insufficient balance")

elif balance - amount < 500:
    print("Minimum balance of Rs.500 must be maintained")

else:
    balance = balance - amount

    print("Transaction Successful!")
    print("Withdrawn: Rs.", amount)
    print("Remaining Balance: Rs.", balance)


## 4. Triangle Type and Validity Checker

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a == b and b == c:
    print("Triangle: Equilateral")

elif a == b or b == c or a == c:
    print("Triangle: Isosceles")

else:
    print("Triangle: Scalene")


##Online Shopping Discount Calculator

amount = float(input("Enter purchase amount: "))


if amount < 1000:
    discount = 0
elif amount < 5000:
    discount = 5
elif amount < 10000:
    discount = 10
else:
    discount = 20

discount_amount = amount * discount / 100
final_amount = amount - discount_amount

    print("Purchase Amount: Rs.", amount)
print("Total Discount:", discount, "%")
print("Final Amount: Rs.", final_amount)
