#--------------------------------------------------------------------------------------------------------#
#                                            1. List                                                     #
# Def: A list is a mutable, ordered collection that allows duplicate values                              #
# Syntax                                                                                                 #
# List_Name = [Value1, Valune2 ..... ValueN]                                                             #
#--------------------------------------------------------------------------------------------------------#


# #APPEND funtion
#cities = ['Mumbai','Chennai','Delhi','Pune','Nashik']
#cities.append('Chennai')


# Slicing List slicing is used to extract a portion of a list using start, stop, and step.
lst = [0, 1, 2, 3, 4, 5]
print(lst[1:3])

#Starting element
print(lst[:2])

#Ending element
print(lst[2:])

#Evry second element
print(lst[::2])

#Reverse list (interview favorite)
print(lst[::-1])

#Negative indexing
print(lst[-4:-1])

# Copy a list (very important)
new_lst = lst[:]
print(new_lst)
new_lst[1:3]= [10, 20]
print(new_lst)



# #Remove Duplicate from List 
# unique = list(set(cities))

# #Difference between append() and extend()?
# a=[1,2]
# a.append([3,4]) # [1, 2, [3, 4]]
# a.extend([3,4]) # [1, 2, 3, 4]
# print('list a =', a)

# #REVERSE Funtion. How to reverse a list?
# a.reverse()
# print('reverse list =', a)

# #Heterogeneous means different types of elements in the same collection.
# data = [1, "Python", 3.5, True]
# print(data)




#--------------------------------------------------------------------------------------------------------#
#                                            2. TUPLE                                                    #
# Def: A tuple is an immutable, ordered collection of elements in Python.                                #
# Syntax                                                                                                 #
# tuple_name = (Value1, Valune2 ..... ValueN)                                                            #
# Why are tuples faster than lists?                                                                      #
# Fixed size,Immutable → less memory, Faster iteration                                                   #
#--------------------------------------------------------------------------------------------------------#


# coordinates = (10.3, 20.5, 9)
# print(coordinates)

# # How to create a single-element tuple?
# p = (1,)
# print(type(p)) # 1. p = (1) -> <class 'int'>  2. p = (1,) -> <class 'tuple'>

# # Can a tuple contain different data types? ANS:  Yes
# data_tuple = (1, "Python", 3.5, True)
# print(data_tuple)

# # Can we modify a tuple?  ANS : NO
# data_tuple[1].append(4)
# print(data_tuple)

# # Tuple unpacking?
# t = (10, 20, 30)
# l, m, n = t
# print(l, m, n)

# # Swap two variables using tuple
# l, m = m, l
# print(l, m, n) 


#-----------------------------------------------------------------------------------------------------------------#
#                                            3. Dictionary                                                        #
# Def: A dictionary is a mutable, unordered (ordered from Python 3.7+), key-value pair data structure in Python,  #
#  where keys are unique and immutable.                                                                           #
# Syntax                                                                                                          #
# dicionary_name = {Key1= Value1, Key2 = Valune2 ..... KeyN = ValueN }                                            #                                                                                             
#-----------------------------------------------------------------------------------------------------------------#

# emp = {
#     "id": 101,
#     "name": "Prakash",
#     "role": "Data Engineer"
# }
# print(emp)

# # get() vs []
# print(emp.get("name")) # Prakash
# print(emp[id]) # Error

# #Can we change values?
# emp["role"]="Senior Data Engineer"
# print(emp)

# # Can keys be list or set?
# #e = {[1,2]: "abc"}   #  Error
# #print(e)

# #Can tuple be a key?
# d= {(1,2): "abc"}   # Valid
# print(d)


#--------------------------------------------------------------------------------------------------------#
#                                            4. SET                                                      #
# Def: A set is a mutable, unordered collection of unique elements in Python.                            #
# Syntax                                                                                                 #
# set_name = (Value1, Valune2 ..... ValueN)                                                              #
#--------------------------------------------------------------------------------------------------------#

# #Set (unordered, unique values only)
# tech = {"Python", "Snowflake", "ETL","ETL"}
# #print(tech)

# # ➕ Add & ➖ Remove
# tech.add("AWS")
# #print(tech)

# tech.remove("ETL")
# #print(tech)

# tech.discard("Snowflake")
# #print(tech)

# #Set Operations (Very Important)
# a = {1, 2, 3}
# b = {3, 4,5}
# #print("Set a: ", a)
# #print("Set b: ", b)

# #UNION
# union_op = a|b  # Union → {1,2,3,4}
# #print("UNION",union_op)

# #Intersection
# intersection_op = a & b  # Intersection → {3}
# #print("Intersection",intersection_op)

# #Difference 
# diff_op = a - b  # Difference → {1,2}
# #print("Difference",diff_op)

# #What is NOT allowed in a set?
# #{1, [2, 3]}   #  Error (list is mutable)

# #Allowed
# #{1, (2, 3)}   # ✅ Tuple is immutable

