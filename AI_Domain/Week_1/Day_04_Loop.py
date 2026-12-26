# Looping Statements

## 1. Strong Number


num = int(input("Enter a number: "))

q = num
total = 0

while num > 0:
    digit = num % 10

    fact = 1
    for i in range(1, digit + 1):
        fact *= i

    total += fact
    num //= 10

if total == q:
    print("Strong Number")
else:
    print("Not a Strong Number")


## 2. Armstrong Number

num = int(input("Enter a number: "))

q = num
digits = len(str(num))
total = 0

while num > 0:
    digit = num % 10
    total += digit ** digits
    num //= 10

if total == q:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")

## 3. Palindrome Number


num = int(input("Enter a number: "))
q = num

s1=str(num)
s1=s1[::-1]

if q == s1:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")


## 4. Perfect Number

num = int(input("Enter a number: "))

total = 0

for i in range(1, num):
    if num % i == 0:
        total += i

if total == num:
    print("Perfect Number")
else:
    print("Not a Perfect Number")

## 5. Fibonacci Series
n = int(intput("Enter no : "))
a=0
b=1
for i in range(n):
    print(a)
    x=a+b
    a=b
    b=x

    