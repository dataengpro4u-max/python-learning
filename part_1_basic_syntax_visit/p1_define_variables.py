# Integer, Float, String, Boolean
# Integer
age = 30
print('age', age)

#Float
price = 12.23
print('price', price)

#String 
name='Prakash'
print('name', name)

#Boolean 
is_active= True
print(is_active)

# What is multiple assignment?
a, b, c = 1, 2, 3 
print(a, b, c)

# Swap two variables without temp variable

a, b = b, a
print(a, b, c)

# What is variable scope?
x = 10

def func():
    x = 5 # Local
    

# What is id()?
x = 10
id(x)

# Why changing one variable affects another?
a = [1, 2]
b = a
b.append(3)
print(b) # 1, 2, 3

# What happens here?
x = y = 10
print(x, y) #10 10 Both reference same object

# Delete a variable
del x 
print(x)