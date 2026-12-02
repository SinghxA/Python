           # OBJECTS AND MEMORY
# course = "OOPS IN PYTHON"
# print(course)
# print(id(course))
# print(type(course))

              # Aliasing
# a=[10,20,30]
# b=a
# print(b is a )
# print(a is b )
# b.append(60)
# print(a,b)

        # IDENTITY AND EQUALITY
# a=[2,4,5]
# b=[2,4,5]
# print(a is b)
# print(a==b)
# ////////////////////////////////////

# z=2+7j
# print(z.real)
# print(z.imag)
# print(type(z))

# ///////////////////////////////////////

# mathod callable attr
# data=[6,8,9]

# action = data.append #YEH ACTION ABB BOUND METHOD HAI DATA SE 

# action(21)

# print(data)

# ////////////////////////////////////

#        MODIFYING ATTRIBUTES


# def course_handler ():
#     print("NOW ITS TIME TO DO")

# course_handler()
# course_handler.status="IN-PROGRESS"
# course_handler.price= 7895

# print(course_handler.price)
# print(course_handler.status)

#  //////////////////////////////
#            IMMUTABLE
# i = 10
# print(id(i))
# i= i+ 90
# print(id(i))
# ////////////////////////////////

#           MUTABLE

# color = ["hina", "burganmdy"]
# print(id(color))
# color.append("fiyahu")
# print(id(color))

# ///////////////////

            #   BREAKING THE LINK              

# org = [3 ,4 ,5,6]

# new_org = org.copy()
# new2 = org[:]

# new_org.append(70)
# print(org)
# print(id(org))
# print(new_org)
# print(id(new_org))
# print(new2)

# //////////////////////////////////

# 1SHALLOW COPY            AND          2 DEEP COPY 


# 1.
# l1 = [1,2,3]

# l2 = l1.copy()

# print(l1)
# print(l2)

# l1.append(44)
# print(l1)
# print(l2)

# 1. shallow copy  when something mutable aaye

# l1 = [3,6,[77,88]]
# l2 = l1.copy()

# print(l1)
# print(l2)

# l1.append(44)
# print(l1)
# print(l2)


# l1[2].append(55)
# # [3, 6, [77, 88,55], 44]
# # [3, 6, [77, 88,55]]

# print(l1)
# print(l2)

# ////////////////////////////////////

import copy 

l1 = [3,6,[77,88]]
l2 = copy.deepcopy(l1)

l1[2].append(55)
# # [3, 6, [77, 88,55], 44]
# # [3, 6, [77, 88,55]]

print(l1)
print(l2)