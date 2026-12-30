'''Multiple level Inheritance'''
#syntax-
#       class Parent1:
#       ---------------
#       class Parent2:
#       --------------]
#        |
#        |
#       class Parent N:
#       ______________
#       class Derived(Parent1,Parent2,.......ParentN):
# ------------------------------------------------------


# class SubjMarks:
#     math=int(input("Enter paper marks of maths: "))
#     DE=int(input("Enter paper marks of DE: "))
#     c=int(input("Enter paper marks of C: "))
#     english=int(input("Enter paper marks of ENGLISH: "))

# class PractMarks:
#     cpract=int(input("Enter practical marks of c lang: "))

# class Result(SubjMarks,PractMarks):
#     print("if student pass in both=subject and practical paer then pass")
    
#     def total(self):
#         if self.math>=40 and self.DE>=40 and self.c>=40 and self.english>=40 and self.cpract>=20:
#             print("Pass")
#         else:
#             print("Fail")

# obj=Result()
# obj.total()


# n=int(input())
# for i in range(1,n+1):
#     print(n,"x",i, "=",i*n)

# n=int(input())
# arr=[]
# for i in range(n):
#     var=int(input())
#     arr.append(var)
# print(arr)
# sum=0
# for i in range(len(arr)-1):
#     if arr[i+1] in arr:
#         sum+=abs(arr[i] - arr[i+1])
# print(sum)


import datetime#datetime formatting
date=datetime.datetime.now()
print("Its now:{:%d/%m/%Y %H:%M:%S}".format(date))