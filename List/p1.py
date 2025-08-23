# import math
# from operator import mul
# from functools import reduce
# import random
# # movies =[]
# # mov=input("Enter a number  ")
# # movies.append(mov)
# # mov=input("Enter a number  ")
# # movies.append(mov)
# # mov=input("Enter a number  ")
# # movies.append(mov)
# # mov=input("Enter a number  ")
# # movies.append(mov)
# # print(movies)
# # marks=[]
# # n=int(input("How many marks you want to store in list : "))
# # for i in range(n):
# #     mov=int(input("Enter a number  "))
# #     marks.append(mov)

# # print(marks)



# # marks.reverse()
# # print(marks)

# # total_sum =sum(marks)
# # print(total_sum)

# # [24, 36, 98, 6, 77, 88, 55, 52, 5, 54, 87, 2, 5, 75, 54, 58, 79, 85, 4, 8]
# # My_list=[8, 4, 85, 79, 58, 54, 75, 5, 2, 87, 54, 5, 52, 55, 88, 77, 6, 98, 36, 5,5,5,5,75,85,45,24]
# # print(My_list)
# # My_list.pop(5)
# # print(My_list)
# # My_list.remove(5)
# # print(My_list)
# # My_list.append(7)
# # print(My_list)
# # power=[math.pow(mark,2 ) for mark in My_list]
# # print(power)
# # sqrt=[math.sqrt(mark)for mark in My_list ]
# # print(sqrt)
# # # My_list.clear()
# # # print(My_list)
# # # My_list.append("Asmit")
# # # print(My_list)
# # # My_list.reverse()
# # # print(list)
# # # My_list.insert(1,"Samit")
# # print(My_list)
# # print(max(My_list))
# # print(min(My_list))
# # print(sum(My_list))
# # print(sum(My_list)/len(My_list))
# # print(len(My_list))
# # My_list.sort()
# # print(My_list)
# # My_list.reverse()
# # print(My_list)
# # My_list.copy()
# # print(My_list)
# # print(My_list.count(5))
# # My_list[0],My_list[7]=My_list[7],My_list[0]
# # print(My_list)
# # if 77 in My_list :
# #     print("Exits ")
# # else:
# #     print("Not found ")
# # greater_number= [num for num in My_list if num>7]
# # print(greater_number)
# # print(My_list)
# # # list.append(greater_number)
# # # print(My_list)
# # odd=0
# # even=0
# # for num in My_list :
# #     if num %2 ==0:
# #         even+=1
# #     else:
# #         odd+=1
# # print("Even numbers ", even) 
# # print("Odd numbers",odd)      
# # odd_numbers=[num for num in My_list if num%2==1]
# # print(odd_numbers) 
# # even_numbers=[num for num in My_list if num%2==0]
# # print(even_numbers) 
# # print(My_list)
# # print(reduce(mul,My_list))
# # # duplicate = []  
# # # s = set() 
# # # for n in My_list:
# # #     if n in s:  
# # #         duplicate.append(n)
# # #     else:
# # #         s.add(n) 
# # # print(duplicate)
# # unique_list=list(set(My_list))
# # print(unique_list)
# # print(My_list)

# #Use of Set 
# #Use of two List
# My_list=[12, 39, 58, 76, 9, 27, 61, 91, 15, 44, 53, 33, 72, 18, 99, 83, 64, 49, 26, 50]
# My_list1=[68, 34, 12, 75, 59, 91, 17, 42, 53, 86, 30, 29, 4, 78, 55, 82, 11, 63, 25, 88]
# c=My_list+My_list1
# print(c)
# print("InterSection  \n")
# print(set(My_list)&set(My_list1))
# print("My_list is ")
# for numbers in My_list:
#     print(numbers)
# print("My_list1 is ")    
# for numbers in My_list1:
#     print(numbers)
# print("Random number in My_list are :")
# print(random.choice(My_list))
# print("Random number in My_list1 are :")
# print(random.choice(My_list1))
# print(My_list==My_list1)
# print("Union is : ")
# print(set(My_list).union(My_list1))
#=========================================================String====================================================================
from itertools import chain
import random
import itertools
from datetime import datetime

list0 = ["sunflower", "rose", "daisy", "tulip", "lily", "orchid", "cactus", "lavender"]
list1=["apple", "banana", "cherry", "date", "elderberry", "fig", "grape", "honeydew",  "kiwi"]
print(list0)

list0.reverse()
print(list0)
print(list1)
list1.reverse()
print(list1)
print(" , ".join(list1))
print(" , ".join(list0))
new_list1= [word.replace("pp", "A") for word in list1]
new_list0=[word.replace("li","B")for word in list0]
print(new_list0)
print(new_list1)
space_remove=["My " , "Name " , "is " ,"    Unknown  " ]
c=["".join(string.split())for string in space_remove]
print(space_remove)
print(c)
print("Random Word in list1")
print(random.choice(list1))
print("Random Word in list0")
print(random.choice(list0))
print("words in list0 : ")
for words in list0:
    print(words)
print("words in list1 : ")
for words in list1:
    print(words)
print("Numeber of string in  list0 : ")
print(len(list0))
print("Numeber of string in  list1 : ")
print(len(list1))
list0.append("Manchester United")
list1.append(" Will Win ")
print(list0[-1])
print(list1[-1])
Outcome=list0[-1]+list1[-1]
print(Outcome)
print(list0)
print(list1)
combine_list=[f"{word0} {word1}" for word0 , word1 in zip(list0,list1)]
print(combine_list)
print("The subset of list0 and list 1 is : ")
combination =list(itertools.product(list0,list1))
print(combination)
print("Finding type or conforming they are lists :")
print(type(list0))
print(type(list1))
print("Current Time :")
print(datetime.now())
print(random.choice([list0,list1]))
print("To Find Random Word From Two List : ")
random_lines=random.choice([list0,list1])
print(random_lines)
print("The Random Word From  The List Is : ")
random_word=random.choice(random_lines)
print(random_word)
