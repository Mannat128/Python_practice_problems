# In this we are practice on loops (while loop & for loop)
#use while loop for these problems - 
'''
# 1. print numbers from 1 to 100
num = 1
while(num<=100):
    print(num)
    num += 1
'''
'''
# 2. print numbers from 100 to 1
num = 100
while(num>=1):
    print(num)
    num -= 1
'''
'''
# 3. print multiplication table of number n
num = int(input("Enter a number : "))
i = 1 
while(i<=10):
    print(num,"*",i,"=",num*i)
    i += 1
'''
'''
# 4. print the ele of following list using a loop -
# [1,4,9,16,25,36,49,64,81,100]
ele_list = [1,4,9,16,25,36,49,64,81,100]
i = 0
while(i<len(ele_list)):
    print(ele_list[i])
    i += 1 
'''
'''
# search for a number x in this tuple using loop  -
# (1,4,9,16,25,36,49,64,81,100)
list = (1,4,9,16,25,36,49,64,81,100)
print("(1,4,9,16,25,36,49,64,81,100)")
num = int(input("Enter a number from the above tuple : "))
i = 0
while(i<len(list)):
    if(num==list[i]):
        print("found")
    i += 1
'''
'''
# for loop
# print the ele of following list using a loop - 
# [1,4,9,16,25,36,49,64,81,100]
list = [1,4,9,16,25,36,49,64,81,100]
for ele in list:
    print(ele)
'''
'''
# Search of num x in this tup using loop -
# (1,4,9,16,25,36,49,64,81,100)
tup = (1,4,9,16,25,36,49,64,81,100)
num = int(input("Enter any num : "))
idx = 0
for ele in tup:
        if(ele==num):
            print("Number is found at idx : ",idx)
        idx +=1
'''


# using for & range()
'''
# print numbers from 1 to 100
for num in range(1,101):
    print(num)
'''
'''
# print numbers from 100 to 1
for i in range(100,0,-1):
    print(i)
'''
'''
# print the multiplication table of n
num = int(input("Enter a number : "))
for i in range(1,11):
    print(num*i)
'''
'''
# WAP to find the sum of first n numbers (using while)
num_list = input("Enter the list of numbers : ")
num = int(input("how many numbers you want to add : "))
i = 0
sum = 0 
while(i<num):
   sum += int(num_list[i])
   i += 1

print("sum of first",num,"numbers are : ",sum)
'''

# WAP to find the factorial of n number (using for)
num = int(input("Enter a number : "))
fact = 1
for i in range(num,0,-1):
    fact *= i
print("The factorial of the given number is : ",fact)