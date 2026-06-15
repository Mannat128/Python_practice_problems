# In this we learn about how to handles the I/O files
# Mainly we use read & write operations in this 
'''
# Here we use read operation to read the file
f = open("demo.txt","r")  
data = f.read()
print(data)
print(type(data))
f.close()
'''
'''
# Here we use write to operation to overwrite the data in file
f = open("demo.txt","w")
data = f.write("I started learning python from few days")
print(data)
f.close()
'''
'''
# When we use append(a) it add the data in end of file
f = open("demo.txt","a")
data = f.write("\n The journey of learning python is going well")
print(data)
f.close()
'''
'''
# For deleting a file using OS module
import os
os.remove("demo.txt")
'''