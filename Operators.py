# In this we learn about operators
# Operators are the symbols to perform some operations on the operands.
"""
1. Arithmatic -> +,-,*,/,%,**
2. Relational/Comparison -> ==,!=,>,<,>=,<= (T/F)
3. Assignment -> =,+=,-=,*=,/=,%=,**=
4. Logical -> not,and,or (T/F)
"""

# Arithmatic operators
# for addition
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a+b
print("Sum = ",c)

# for subtraction
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a-b
print("Diff = ",c)

# for multiplication
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a*b
print("Mul = ",c)

# for division
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a/b
print("Div = ",c)

# for remainder
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a%b
print("Rem = ",c)

# for power
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a**b
print("Power = ",c)

# Relational/Compariosn operator 
# eqaul to (==)
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a==b
print(c)

# not equal to (!=)
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a!=b
print(c)

# Greater than (>)
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a>b
print(c)

# Less than (<)
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a<b
print(c)

# Greater than equal to (>=)
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a>=b
print(c)

# Less than eqaul to (<=)
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c = a<=b
print(c)

# Assignment Operator 
# Basic assignment 
a = 10
print ("The value of a : ",a)

# Add & assign
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c += b
print(c)

# Subtract & assign
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c -= b
print(c)

# Multiply & assign
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c *= b
print(c)

# Divide & assign
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c /= b
print(c)

# Modulus & assign
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c %= b
print(c)

# Floor divison
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c //= b
print(c)

# Power & assign
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
c **= b
print(c)

# Logical Operators
# not -> Reverse the result
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
print(not(a>b))

# and -> Both conditions must be true
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
print(a>b and b<a)

# or -> At least one condition must be true
a = int(input("Enter the 1st no. :"))
b = int(input("Enter the 2nd no. : "))
print(a<b or a>b)













