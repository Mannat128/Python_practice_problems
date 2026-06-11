# In this we learn about some string functions
"""
str = "how are you?"
print(str.endswith("u?"))          #return true if str ends with the given word
print(str.capitalize())            #capatalize firt ch
print(str.replace("you","they"))   #replace the occurances
print(str.count("o"))            #count the occurance of substr
print(str.find("you"))             #return 1st index of 1st occurance 
"""

"""
#WAP to input's user first name and prints it's length
first_name = str(input("Enter your first name : "))
last_name = str(input("Enter your last name :"))
print("Welcome! ",(first_name.capitalize())+" "+last_name)   #here(str.capitalize()) used to capital 1st ch
print("The length of first_name is ",len(first_name))        #here len(str) is used to print length
"""

#WAP to find the occurances of (a) in a string
str = input("Describe yourself : ")
print(str)
print("In this 'a' present ",str.count("a")," times ")     #here we use str.count() for count the occurance of a