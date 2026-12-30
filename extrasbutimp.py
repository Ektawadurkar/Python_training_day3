# val=[1,2,3,5,5,5,1,2,4,4,6,6,6]
# print(val.index(1))
# print(val.index(2))
# print(val.index(3))
# print(val.index(4))
# print(val.index(5))
# print(val.index(6))


# s=[i*i for i in range(1,11)]
# print(s)

# val=[2**i for i in range(1,6)]
# print(val)


# val2=[i for i in s if i%2==0]
# print(val2)

# squares={x:x*x for x in range(1,6)}
# print(squares)

# double={x:x*x for x in range(1,6)}
# print(double)



# a,b=[int(x) for x in input("Enter 2 nos").split()]
# print("Product :",a*b)


# a,b,c=[float(x) for x in input("Enter 3 float nos: ").split()]
# print("Sum ",a+b+c)


# s="difficulteasydifficulteasy"
# s1=s.replace("difficult","easy")
# print(s1)
# s="abababababababab"
# s1=s.replace("a","b")
# print(s1)

def solve():
    c=0
    monthly_saving=int(input())
    goal=int(input())
    i=1
    while i<=goal:
        i+=1
    print(monthly_saving/goal)


if __name__ == "__main__":
    solve()
