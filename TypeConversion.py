# In this we learn about type conversion
# converting one type of variable into another type of variable
"""
1. Type conversion - automatically
2. Type casting - manually
"""
# Type conversion
a = 4
b = 6.22
print(a+b)        # It gives float value bcz float has extra info & it is superior than int

# Type casting
"""
A = "2"
B = 3
print(A+B)        # It gives error bcz py does not automatically support str+int
print(type(A))    # A is of str type
"""
# Now the correct way of adding str(but in valid data/number not ch or word)+int
x = "6"
y = 24
x = int(x)       # manually we convert str(valid data/number) into int 
print(type(x))   # It shows datatype int
print(x+y) 