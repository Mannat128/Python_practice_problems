# In this we learn about Set & dectionary
'''
# Store following words meaning in a dict - 
# "table":"a piece of furniture","list of facts and figures"
# "cat":"a small animal"

dict = {
    "table":["a piece of furniture","list of facts and figures"],
    "cat" :["a small animal"]
}
print(dict)
'''
'''
# You are given a list of subjects for students.
# Assume one classroom is required for 1 subject.
#how many classroom needed by all students.
#"python","java","c++","python","javascript","java","python","java","c++","c"

sub = {"python","java","c++","python","javascript","java","python","java","c++","c"}
print("Subjects are : ",sub)
print("Number of Classroom needed are :",len(sub))
'''

#WAP to enter marks of 3 subjects from the user and store them in a dict.
#Start with an empty dict,add one by one ,use sub name as key & marks as value.
mark = {}
mark1 = int(input("Enter your marks of python : "))
mark.update({"python":mark1})
mark2 = float(input("Enter your marks of java : "))
mark.update({"java":mark2})
mark3 = float(input("Enter your marks of DSA : "))
mark.update({"DSA":mark3})
print(mark)

'''
#figure out a way to store 9 & 9.0 as separate values in the set
val = {
    ("float",9.0),
    ("int",9)
}
print(val)
'''