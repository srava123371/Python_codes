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
'''Diamond Pattern'''
'''n=5
for i in range(1,n+1):
    print(" "*(n-i)+"* "*i,end=" ")
    print()
for i in range(n-1,-1,-1):
    print(" "*(n-i)+"* "*i,end=" ")
    print()
'''
'''Hallow Square Pattern'''
'''n=5
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''hallow pyramid pattern'''
'''n=10
for i in range(n):
    for j in range(2*n-1):
        if j==n+i-1 or j==n-i-1 or i==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''Butterfly Pattern'''
'''n=5
# Upper part
for i in range(1, n+1):
    print("*" * i + " " * (2 * (n-i)) + "*" * i)
# Lower part
for i in range(n, 0, -1):
    print("*" * i + " " * (2 * (n-i)) + "*" * i)
'''
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
    

