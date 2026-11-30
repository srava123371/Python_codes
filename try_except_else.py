print("secure")
lst=[10,20,0,40,50]
d={1:'c',2:'java',3:'python',4:'c++'}
try:
    r=int(input())
    print(d[r])
    num=int(input())
    den=int(input())
    print(lst[num]/lst[den])
except KeyError:
    print("ker error")
except IndexError:
    print("index error")
except ZeroDivisionError:
    print("0 error")
except:
    print("plaese provide")
print("successfully")


