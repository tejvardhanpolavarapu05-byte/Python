"""
Python ---> POP,OOP
POP --->Procedure Oriented Programming ---->Functions

Function ---> A Function is a block of code (statements) which performs a specific task.It
is a reusable code ---> readability and easy to maintain...

User Defined Function ---> def
Built-in Functions ---> Python by default(print,len,min,max,sorted,str,list,bool,dict...)
Anonymous Functions ---> Nameless Functions ---> Factorial,Fibonacci --->Decorators
Recursive Functions ---> Recursion ---> Factorial, Fibonacci ----> Decorators

Syntax:

def fname(parameters): #Function header
      '''Doc String (Description of function)'''
    statement(s).... #Body of Function
    .......
    return value(s)
fname(args) #function call

#Simple Function to understand the reusability
'''a=20
b=1
print(a+b)
'''
def add(a,b):
    '''This function returns the sum of given objects'''
    c=a+b
    print(c)
    return c
add(24,25)
add(13,12)
add('code','gnan')
add([1,2],[3,4,5])


def add(a,b):
    '''Sample Add function'''
    return f'Result is {a+b}'
c,d=map(int,input().split())
print(add(c,d))
print(add("code","gnan"))
g,h=67,-45
e=add(g,h) #Assigning Function to a variable

print(e)
"""
#Functions are also objects

def greeting():
    '''Greeting to the User'''
    return '''Hey guys","Welcome to ","Codegnan'''

print(greeting()*5)
print(type(greeting()))
print(type(greeting))


























