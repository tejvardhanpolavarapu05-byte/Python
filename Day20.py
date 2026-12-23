"""
Functions ---> A reusable block of code which performs a specific task..

def fname(parameters): #fun defn ---> formal arguments
    '''Doc string'''
    statments(s)...
    ...
    return value(s)...
fname(args) #actual arguments

Positional Arguments ---> count of arguments to be matched
Default arguments ---> we can make arguements as default
Keyword arguments ---> order/keyword name to be matched
Variable length arguments (*args) ---> we can pass any number of postnl
arguments
Keyword variable length arguments(**kwargs) --->we can pass any number of keyword
arguments


#Positional arguments  ----> Count of arguments to be matched
def data(a,b,c):
      '''Function to perform Arthematic Operations'''
      d=a+b+c
      e=a-b-c
      f=a*b*c
      g=a/b/c
      return d,e,f,g
print(data(12,3,1))
#print(data(23,1)) #TypeError as count is mismatched
#print(data(1,4,5,6,7)) #TyoeError --->takes only 3 arguments
d,e,f=map(int,input().split())
result=data(d,e,f)
print(f'Result is {result}')

#Default arguments  -----> we can arguments as default
def data(a,b=5,c=2):#non-default arguments always folllows default arguments
    '''Functions to perfrom Arthimetic Operations'''
    d=a+b+c
    e=a-b-c
    f=a*b*c
    g=a/b/c
    return d,e,f,g
print(data(2,4,6))
print(data(12))#here we need not mention other args as they are default
print(data(2,4))#here one default argument taken
d=int(input())
print(data(d))#mandatory count to be matched
print(data(a=34,4,6))

#Keyword argumements --->Keyword name to be matched
#Grocery Purchase
def grocery(item,price):
    '''Usage of Keyword arguments'''
    print(f'Item is {item}')
    print(f'Value of item is {price}')
grocery("Milk",35)
#grocery(40,"Bread") #In this case order differs result changes
print(grocery(price=40,item='Bread')) #returns None also output
#grocery(items='Jam',price=60) #TypeError ---> keyword argument mismatch
"""
#Variable length arguments ----> We can capture any number of positional
#arguments,we use (*args),captures excess positional arguments and
#pack them into

def sample(*a):
    '''Usage of arbitary arguments'''
    print(a)
    print(type(a))
sample()
sample(1,2)
sample('saketh','codegnan')
sample([12,3,4,5])






































