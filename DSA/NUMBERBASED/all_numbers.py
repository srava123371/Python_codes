'''n=12
for i in range(1,n+1):
    if n%i==0:
        print(i,end=" ")
'''
'''n=5
fact=1
for i in range(2,n+1):
    fact=fact*i
print(fact)
'''
'''perfect number'''
'''n=6
sum=0
for i in range(1,n):
    if n%i==0:
        sum=sum+i
if sum==n:
    print("perfect number")
else:
    print("not")
'''
'''binary to integer'''
n=1010
s=len(str(n))
pow=1
t=0
while n>0:
    d=n%10
    t=t+(2**pow)*d
    pow=pow+1
    n=n//10
print(t)




   


