'''n=5
for i in range(1,n+1):
        print("*"*i,end="")
        print()

'''
'''n=5
for i in range(n-1,-1,-1):
        print("*"*i,end="")
        print()
'''
'''n=5
for i in range(1,n+1):
    print(" "*(n-i)+"* "*i,end=" ")
    print()
'''
'''n=10
for i in range(n-1,-1,-1):
    print(" "*(n-i)+"* "*i,end=" ")
    print()
'''

'''n=5
for i in range(1,n+1):
    print(" "*(n-i)+"* "*i,end=" ")
    print()
for i in range(n-1,-1,-1):
    print(" "*(n-i)+"* "*i,end=" ")
    print()
'''
n=5
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

