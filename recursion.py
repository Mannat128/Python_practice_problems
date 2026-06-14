  # when a function calls itself reapeatedly i.e recursion
'''
# In this program we recursive function to run num from 5-1
def num(n):
    if(n==0):       # base case
        return
    print(n)
    num(n-1)
num(5)
'''
'''
# WARF for factorial
def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return fact(n-1)*n
print(fact(5))
'''
'''
# WARF to calculate the sum of first n natural numbers
def natural_num(n):
    if(n==1):
        return 0
    else:
        return natural_num(n-1) + n
print(natural_num(8))
'''
'''
# WARF to print all ele in a list 
# In this we use list & index as parameters
def ele(lst,idx=0):
    if(idx==len(lst)):
        return
    print(lst[idx])
    ele(lst,idx+1)

id = [101,102,103,104]
ele(id)
'''