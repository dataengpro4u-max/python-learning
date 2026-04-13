
#--------------------------------------------------------------------------------------------------------#
#                                            LOOP                                                        #
# Def: A loop is used to execute a block of code repeatedly until a condition is met.                    #
# What are the types of loops in Python?                                                                 #
# 1. for loop                                                                                            #
# 2. while loop                                                                                          #  
#--------------------------------------------------------------------------------------------------------#


# # 1.  for loop
# #eg.1 for with List 
# cities = ['Mumbai','Pune','Delhi']
# for city in cities:
#     print(city)

# num = (1,2,3)
# for id in num:
#     print(id)

# for i in range(3):
#     print(i)
# else:
#     print('Loop finished')

# for i in range(2):
#     for j in range(2):
#         print(i, j)


# #range(start, stop, step)
# for i in range(1,10,2):
#     print(i)

# # break function: Terminates the loop completely.
# print('\nfor loop with Break funtion')
# for i in range(5):
#     if i==3:
#         break
#     print('Break the loop at: ', i)


# # continue: Skips the current iteration and moves to the next iteration.
# print('\nfor loop with Continue funtion')
# for i in range(5):
#     if i==2:
#         continue
#     print('continue function', i)


# # pass - does nothing and allows the loop to continue normally
# print('\nfor loop with pass funtion')
# for i in range(3):
#     pass
#     print(i)




#while loop

# count = 0
# while count < 3:
#     print("Looping count", count)
#     count+=1

# #Using break in while
# i=0
# while i<5:
#     if i==3:
#         break
#     print(i)
#     i+=1

#Using continue in while
i=0
while i<5:
    if i==3:
        continue
    print(i)
    i+=1