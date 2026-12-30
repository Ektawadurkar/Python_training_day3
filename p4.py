'''
a a a a a 
b b b b b 
c c c c c 
d d d d d 
e e e e e 
'''

n=int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        print(chr(96+i),end=" ") #ascii
    print()

#------------------------------------------------------------------------------------------------------------

'''
A A A A A 
B B B B B 
C C C C C 
D D D D D 
E E E E E 
'''
n=int(input())  #5
for i in range(1,n+1): 
    for j in range(1,n+1):
        print(chr(64+i),end=" ") #ASCII
    print()