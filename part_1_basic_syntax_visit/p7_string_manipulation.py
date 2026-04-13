# #----------------------------------------------------------------------------------------------------------------
# #
# #                              String Manipulation
# # 1. Find Substring
# #----------------------------------------------------------------------------------------------------------------

# # 1. Find Substring
# name =  "Hello, World"
# print(name.find("World"))

# # 2. Replace Substring
# print(name.replace("World", "Python"))

# # 3.Split String
# print(name.split(","))

# s = "Python"
# print(s)

# # Common String Operations
# #length
# print("length function: ",len(s))

# # Indexing & Slicing
# print(s[0])
# print(s[-1])
# print(s[::-1])
# print(s[1:4])

# # Concatenation
# print("Water"+ "melon")

# # Repetition
# print("Hi"*3)

# #Common String Methods (VERY IMPORTANT)
# #Case Conversion
# print("upper ", s.upper())
# print("lower ", s.lower())
# print("title ", s.title())
# print("capitalize ", s.capitalize())

# #Remove Spaces
# s = "Python"
# print(s.strip())
# print(s.lstrip())
# print(s.rstrip())

# #Replace
# print(s.replace(" P","J"))

# #Split & Join ⭐ Interview Favorite
# print("one,two,three".split(","))
# print(",".join(["one", "two", "three"]))

# # Check String Content
# print("isalpha ",s.isalpha())
# print("isdigit ",s.isdigit())
# print("startswith ",s.startswith(" Py"))
# print("endswith ",s.endswith("on "))

# # Search & Count
# print(s.find("l"))  #-1
# print(s.count("y")) #1

# #Reverse a string
# print("Reverse string", s[::-1]) # nohtyP

# #Check palindrome
# print(s==s[::-1]) #False

# #Remove duplicate characters
# print("".join(set("banana"))) #  abn -> Order not preserved

# #count word frequency 
# from collections import Counter
# result = Counter("banana")
# print(result) # Counter({'a': 3, 'n': 2, 'b': 1})

# #Anagram check
# a = "listen"
# b = "silent"

# print(sorted(a) == sorted(b)) #True

# # String Formatting VERY IMPORTANT
# # f-strings (BEST)
# name = "Prakash"
# age = 30
# print(f"My name is {name} and age is {age}")

# # format()
# print("My name is {} and age is {}".format(name, age))

s = "hello"
s.upper()
print(s)   #
