'''
A 
B B 
C C C 
D D D D 
E E E E E
'''


n=int(input("Enter nos of row"))
for i in range(1,n+1):
    for j in range(1,1+i):
        print(chr(64+i),end=" ")
    print()