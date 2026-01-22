#-----------------------------------------
# DAY 1 practice
#-----------------------------------------
# print 100 nums
for i in range(101):
        print(i)
#-----------------------------------------
# 1- 100 even numbers
for i in range(101):
    if i % 2 == 0:
        print(i)
#-----------------------------------------
#1-100 odd numbers
for i in range(101):
    if i % 2:
        print(i)
#-----------------------------------------
# sum of first 10 numbers 
a = 0
for i in range(11):
    a += i
print(a) 

#DSA
#--------------------------------------------
# dsa [maximum number in a list ]
arr = [10, 25, 3, 98, 45]
a=arr[0]
for i in arr :
    if i > a:
        a = i
print(a)

# or we can use [max] in built in  function 
arr = [10, 25, 3, 98, 45]
print(max(arr))

#--------------------------------------------

#reverse the string

arr = [10, 25, 3, 98, 45]
a=[]
for i in arr[::-1]:
    a.append(i)
print (a)

# same but another method
arr = [10, 25, 3, 98, 45]
print(arr[::-1])
#----------------------------------------------
# count even numbers in a list
arr = [1, 2, 3, 4, 5, 6]
a=[]
for i in arr:
    if i%2==0:
        a.append(i)
print(len(a))

# same in diffrent way 
arr = [1, 2, 3, 4, 5, 6]
count = 0
for i in arr:
    if i % 2 == 0:
        count += 1
print(count)
