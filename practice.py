'''
# 1. Take two numbers as input & print their sum
num1 = int(input("Enter 1st number : "))
num2 = int(input("Enter 2nd number : "))
sum = num1+num2
print("sum of given numbers is : ",sum)
'''
'''
# 2. Take length & breadth from user & print the area
length = int(input("Enter the length : "))
breadth = int(input("Enter the breadth : "))
area = length*breadth
print("The area of rectangle is : ",area)
'''
'''
# 3. Input two var & swap them without using third var
var1 = "hey!"
var2 = "bey!"
var1,var2 = var2,var1
print(var1,var2)
'''
'''
# 4. Take a number & print - sqaure & cube 
num = int(input("Enter a number : "))
square = num**2
cube = num**3
print("Square of given number is : ",square)
print("Cube of given number is : ",cube)
'''
'''
# 5. Input a number & check whether it is even or odd using conditional statement
num = int(input("Enter a number :"))
if(num%2==0):
    print("The given number is even")
else:
    print("The given number is odd")
'''
'''
# 6.Take input from user & prints its datatype using type()
data = input("Enter any kind of data : ")
print("Your datatype is : ",type(data))
'''
'''
# 7.Take two num & an operator (+-/*) from user & perform operations
num1 = int(input("Enter 1st number : "))
num2 = int(input("Enter 2nd number : "))
opt = (input("Enter an operator : "))
if(opt=="+"):
    print("After using operator the value is : ",num1+num2)
elif(opt=="*"):
    print("After using operator the value is : ",num1*num2)
elif(opt=="-"):
    print("After using operator the value is : ",num1-num2)
elif(opt=="/"):
    print("After using operator the value is : ",num1-num2)
else:
    print("Invalid operator")
'''
'''
# 8.Take two number & print - greater than,lessthan,equalto
num1 = int(input("Enter 1st number : "))
num2 = int(input("Enter 2nd number : "))
print("Greater than : ",num1>num2)
print("less than : ",num1<num2)
print("equal to  : ",num1==num2)
'''
'''
# 9.Convert celsius into fahrenheit (F =(C*1.8)+32)
cel = int(input("Enter a value as celsius : "))
fah = (cel*1.8)+32
print("In fahrenheit : ",fah)
'''
'''
# 10.Take a string input and prints its length
str = input("Enter a word :")
print(str)
print("The length of your word is : ",len(str))
'''
'''
# 11.Reverse a string
word = input("Enter a word :")
rev_word = word[::-1]
print("Reversed word : ",rev_word)
'''
'''
# 12.Take a string & count vowels present in it
word = input("Enter a word :")
count = 0
for character in word:
    if(character in"aeiouAEIOU"):
        count += 1
print("The number of vowels in your word is : ",count)
'''
'''
# 13.Check whether a string is palindrome or not
string = input("Enter a string : ")
rev_string = string[::-1]
if(string==rev_string):
    print("It is palindrome")
else:
    print("It is not a palindrome")
'''
'''
# 14.Convert a string in lowercase to uppercase
string = input("Enter a string : ")
print(string.upper())
'''
'''
# 15.Take 3 num & print largest using conditional statement
num1 = int(input("Enter 1st number : "))
num2 = int(input("Enter 2nd number : "))
num3 = int(input("Enter 3rd number : "))
if(num1>num2 and num1>num3):
    print(num1," is the largest number")
elif(num2>num1 and num2>num3):
    print(num2," is the largest number")
else:
    print(num3," is the largest number")
'''
'''
# 16. Check whether a year is leap year or not using conditional statement
year = int(input("Enter a year : "))
if(year%4==0):
    print("This year is a leap year")
else:
    print("This year is not a leap year")
'''
'''
# 17. Takes marks input & print grade (90+ = A,70+ = B,50+ =c,below 50 = fail)
mark1 = float(input("Enter your marks/50 of Python : "))
mark2 = float(input("Enter your marks/50 of Java : "))
mark3 = float(input("Enter your marks/50 of DSA : "))
mark4 = float(input("Enter your marks/50 of UNIX : "))
sum = mark1+mark2+mark3+mark4
print("Your total marks is : ",sum)
per = sum/200*100
print("percentage : ",per)
if(per>=90):
    print("Your grade is A")
elif(per>=70 and per<90):
    print("Your grade is B")
elif(per>=50 and per<70):
    print("Your grade is C")
else:
    print("Fail")
'''
'''
# 18. Check number category (+ve,-ve,zero) using conditionals
num = int(input("Enter a number : "))
if(num>0):
    print("The given number is a positive number ")
elif(num<0):
    print("The given number is a negative number ")
else:
    print("The given number is a zero ")
'''
'''
# 19. Print num from 1 to 10 - using for loop & while loop both one by one
# by using while loop
num = 1
while(num<=10):
    print(num)
    num +=1
# by using for loop
for i in range(1,11):
    print(i)
 '''
'''
# 20. Find sum of natural numbers from 1 to n (1+2+3__+n=n(n+1)/2)
num = int(input("Enter a number : "))
sum = 0
for i in range(1,num+1):
    sum = sum + i
print("The sum of natural number is : ",sum)
'''
'''
# 21. Print table of a number
num = int(input("Enter a number : "))
mul = 1
for i in range(1,11):
      mul = num*i
      print(num,"*",i,"=",mul)
'''
'''
# 22. Find factorial using loop
num = int(input("Enter a number : "))
mul = 1
for i in range(num,mul,-1):
      mul = i*mul
print("The factorial of given number is : ",mul)
'''
'''
# 23. Input a number & count total digits
num = input("Enter a number : ")
count = 0
for i in num:
    count += 1
print("Total number of digits are : ",count)
'''
'''
# 24. Print sum of digits
num = input("Enter a number : ")
sum = 0
for i in num:
    sum += int(i)
print("The sum of digits are : ",sum)
'''
'''
# 25. Check whether a number is prime or not using loop(only diviisble of itself & 1)
num = int(input("Enter a number : "))
count = 0
for i in range(1,num+1):
    if(num%i==0):
     count += 1
if(count==2):
     print("It is a prime number")
else:
     print("It is not a prime number")
'''
'''
# 26. password checker - ask user for pass If pass. is "python123" print "Access Granted" else "Wrong Pass"
pasw = "python123"
password = input("Enter the password : ")
if(pasw==password):
    print("Access Granted")
else:
    print("Wrong password")
'''
'''
# 27. ATM mini program - Menu : Check balance,deposit,withdraw (use conditionals)
menu1 = "Check Balance"
menu2 = "Deposit amount"
menu3 = "Withdraw amount"
print("What you want to do? - ",menu1,"",menu2,"",menu3)
atm = input("Enter here : ")
balance = int(2000)
if(atm==menu1):
    print("Your total balance is : ",balance)
elif(menu2==atm):
    dep = int(input("Enter the amount : "))
    updated_balance = dep+balance
    print("updated amount : ",updated_balance)
elif(menu3==atm):
    withdraw = int(input("Enter the amount : "))
    updated_balance = balance-withdraw
    print("updated amount : ",updated_balance)
else:
    print("Invalid choice")
    print("Thankyou")
'''

# 28. Guess the number game - Store a num & ask user to guess it
# 29. Fibonacci series - Print first n Fibonacci numbers
# 30. Pattern printing - *
#                        **
#                        ***
#                        ****