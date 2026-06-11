# In this we learn about functions
# functions are the set of reusable block of code
'''
# WAF to print the length of a list (list is the parameter)
marvels = ["Ironman","Hulk","Spiderman","Blackwidow","Wanda","Thor"]
def length (marvels):
    print(marvels)
    print("The length of list is : ",len(marvels))
length(marvels)
'''          
'''
# WAF to print the elements of a list in a single line (list is the parameter)
cartoon = ["Shinchan","Ben10","Doreamon","Shiva","Motu Patlu","Sofia the first"]
def cart_len(cartoon):
    for items in cartoon:
        print(items,end=" ")
cart_len(cartoon)
'''
'''
# WAF to find the factorial of n (n is the parameter)
def fact(n):
    i = 1
    mul = 1
    for i in range(1,n+1):
        mul = mul*i
    print("The factorial of the given num is : ",mul)
fact(5)
'''
'''
# WAF to convert USD to INR (INR = USD * Exchange rate)
def money_converter(USD):
    Exchange_rate = 94.43
    INR = USD*Exchange_rate
    print("Total INR : ",INR)
money_converter(5) 
'''
'''
# WAF to find that n is odd or even
n = int(input("Enter a number : "))
def number(n):
    if(n%2==0):
        print("The given number is even")
    else:
        print("The given number is odd")
number(n)
'''

