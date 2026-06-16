#In this we learn about OOPs 
# It contains class (bluprint/template) & object (real instance)
'''
# Here we simply give example for making class & obj
class student:
    name = "Mannat"
s1 = student()
print(s1.name)
'''
'''
# constructor - (__init__()) function
class student:
    def __init__(self,name):
        self.name = name
s1 = student("Mannat")
print(s1.name)
s2 = student("Ankita")
print(s2.name)
'''
'''
# class and instance attributes
class students:
    college_name = "Tech University"    # class attribute
    def __init__(self,name,id):
        self.name = name                # instance attribute
        self.id = id                    # instance attribute
s1 = students("Mannat",101)
s2 = students("Ankita",102)
print(s1.name,s1.id,s1.college_name)
print(s2.name,s2.id,s2.college_name)
'''
'''
# Methods - these are functions that belongs to object
class students:
    college_name = "Tech University" 
    def __init__(self,name,id):
        self.name = name                
        self.id = id    
    def welcome(self):
        print("welcome students")
s1 = students("Mannat",101)
s2 = students("Ankita",102)
s1.welcome()
print(s1.name,s1.id,s1.college_name)
print(s2.name,s2.id,s2.college_name)
'''
'''
# create student class that takes names & marks of 3 sub as arguments in constructor.
# then create a method to print average
class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def average(self):
        sum = 0
        for value in self.marks:
            sum += value
        print(self.name," your average score is : ",sum/3)
s1 = student("Mannat",[82,89,94])
s2 = student("Harsh",[93,88,95])
s1.average()
s2.average()
'''
'''
# Static method
class students:
    college_name = "Tech University" 
    def __init__(self,name,id):
        self.name = name                
        self.id = id  
    @staticmethod    #decorator - which take parameter in function and in output
    def welcome():
        print("welcome students")
s1 = students("Mannat",101)
s2 = students("Ankita",102)
s1.welcome()
print(s1.name,s1.id,s1.college_name)
print(s2.name,s2.id,s2.college_name)
'''



