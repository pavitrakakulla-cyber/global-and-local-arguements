'''#global and local variables
#first case of global variable
a=3
def check():
    print("inside value is",a)
check()
print("outside  value is",a)

#second case global variables
a=4
def check2():
    a=10
    print("inside value is ",a)







#third case of both global and local variables
a=2
b=9
def check2():
    a=10
    print("inside value is",a)
    a=5
    print("updated value is",a+10)
    b=13#loal variable
    b=b+a
    print("value of b is",b)
check2()

print("a value is",a)



#usage of global keyword
a=4
def final():
    global a,b
    print("inside value is",a)
    a=3
    print("updated value is",a)
    b=20
    b=b+a
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)
'''
#generators

'''a=[i for i in range(19)]
print(a)
print(type(a))'''

'''a=(i for i in range(15))
#print(a)
print(*a)
print(type(a))'''


'''a=(i for i in range(14))
#print(list(a))
#print(tuple(a))
print(set(a))
print(type(a))'''


#
'''a,b=[int(x) for x in input("enter the values").split(" ")]
def check(a,b):
    while a<b:
        #yield a
        a=a+1
        yield a
print(*check(a,b))'''


'''a,b=[int(x) for x in input("enter the values").split(" ")]
def check(a,b):
    while a<b:
        a=a+1
        return a
print(check(a,b))'''


#yield vs return
'''def mygen():
    #return "python"
    #return "java"
    #return "c"
    return "python","java","c"
print(*mygen())'''


'''def mygen():
    yield "apple"
    yield "grapes"
    yield "banana"
#print(*mygen())

#next()
d=mygen()
print(next(d))
print(next(d))
print(next(d))
print(next(d))'''


#fromkeys
'''a="codegnan"
print(a)
print(list(a))
print(tuple(a))
print(set(a))
#print(dict(a))
b=dict.fromkeys(a)
print(b)

b=dict.fromkeys(a,"pavithra")
print(b)

b["g"]="java"
print(b)'''



#eval()
'''while True:
    a=int(input("a value is"))
    b=int(input("b value is"))
    print(a+b)'''

'''while True:
    a=float(input("a value is"))
    b=float(input("b value is"))
    print(a+b)'''

'''while True:
    a=input("a value is")
    b=input("b value is")
    print(a+b)'''
'''while True:
    a=eval(input("a value is"))
    b=eval(input("b value is"))
    print(a+b)'''
#zip() we can combine multiple functions into one colletion

'''a=[1,2,3,4,5]
names=["honey","sweety","pooja","joy","abhi"]
print(a+names)

b=zip(a,names)
print(b)

c=list(zip(a,names))
print(c)

c=tuple(zip(a,names))
print(c)

c=set(zip(a,names))
print(c)

c=dict(zip(a,names))
print(c)'''


#enumarate() we can give counter to the collection
names=["pavithra","pooja","sreeja"]
'''for i in range(len(names)):
    print(i,names[i])'''


b=list(enumerate(names))
print(*b)

b=tuple(enumerate(names))
print(b)

b=set(enumerate(names))
print(b)

b=dict(enumerate(names))
print(b)






























































































































