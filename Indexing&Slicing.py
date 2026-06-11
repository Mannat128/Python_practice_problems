#In this we learn about string indexing & slicing
"""
1.Indexing -> Each ch has a position called index
2.Slicing -> used to get a part of string
=> ending index is not including slicing
"""
a = "Welcome! User"
print(a[7])            # it prints ch on 7 index
print(a[3:8])          # it prints ch from 3 to 7
print(a[2:len(a)])     # it prints ch from 2 to end bcz len of str is +1
print(a[:10])          # it prints ch automatically from 0 to 10
print(a[7:])           # it prints  ch from 7 to end automatically