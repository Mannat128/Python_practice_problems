# In the we learn about conditional statement
# It checks an condition and perform an action based on whether the condition is true or false
# Syntax ->  if-elif-else

#WAP to grade students based on marks
marks = int(input("Enter your marks : "))
if(marks>=80):
    print("Your grade is A")
elif(marks>=60):
    print("Your grade is B")
elif(marks>=40):
    print("Your grade is C")
elif(marks>=30):
    print("Your grade is D")
else:
    print("Fail")