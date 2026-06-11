# In this we learn about list[] & tuples() 
'''
# WAP to count the number of students with "A" grade in following tuple -
# ["C","A","D","B","B","A","A","D"]
grades = ["C","A","D","B","B","A","A","D"]
print("The number of students got Grade 'A' : ",grades.count("A"))   #here we use count() for count the no. of A 
'''
'''
# Store the above values in the list & sort them from A to D
grades = ("C","A","D","B","B","A","A","D")
print("In unsorted way : ",grades)
print(type(grades))
grade_list = list(grades)
grade_list.sort()
print("Sorted list : ",grade_list)
print(type(grade_list))
'''
'''
# WAP to ask the user to enter names of their 3 fav movies & store them in a list
mov1 = input("Enter your 1st fav movie : ")
mov2 = input("Enter your 2nd fav movie : ")
mov3 = input("Enter your 3rd fav movie : ")
fav_mov = [mov1,mov2,mov3]
print(fav_mov)
'''
# WAP to check if list contain a palindrome of elements
list = list(input("Enter any element : "))
rev_list = list.copy()
rev_list.reverse()
if(list==rev_list):
    print("palindrome")
else:
    print("not palindrome") 