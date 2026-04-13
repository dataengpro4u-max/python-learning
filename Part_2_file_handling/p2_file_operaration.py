#----------------------------------------------------------------------------------------------------#
#
# FILE HANDLING
#
#----------------------------------------------------------------------------------------------------#

# 1. Open a File
# Method 1
# file = open("/Users/prakash.sherekar/Documents/employees.csv", "r")

# # 2. Read file contain
# contain =  file.read()
# print(contain)

# Method 2 
with open("/Users/prakash.sherekar/Documents/employees.csv", "r") as file:
    print(file.read())

# File automatically closes
# Safer and cleaner



