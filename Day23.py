"""
#Usage of Variable length and Keyword Variable length arguments

def scores(*marks,branch="Codegnan",**names):
    '''Scores Scenario with Variable and Keyword variable length args'''
    print(marks)
    print(marks)
    total=0
    for mark in marks:
         if type(mark) in (int,float):
             total+=mark
             print(f'Total Marks are:{total}')
    for name,value in names.items():
                 print(f'Name:{name}')
                 print(f'Value:{value}')
    print(f'Branch is {branch}')  
scores(25,20,15,18,16,name="Ajay",place="Vizag",batch="PFS-VSP-007")
#Positional arguments always follows keyword arguments
#Non default always follows default args

#Scope ---> Determines where a variable can be accessed within a program
#A variable is only accessible within the region where it is defined...

Types of Scope: Local Scope,Global Scope, Global Keyword,Non Local Scope

#Local Scope: Variables defined and accessible only inside the function..

def fname():
    '''Usage of Local Variables'''
    name="Codegnan"
    return f'{name} is in Vizag'
print(fname())
#print(name0 #NameError as Local Scope name is inside the function
print(fname())
name="Saketh"
print(name)


#Global Variable ----> A variable declared outside all functions is called a
#global variable.It can be accessed from anywhere in the program
name="Codegnan"
def uname():
    '''Global Scope'''
    return f'{name} is in Vizag,Vijayawada and Hyderabad.'
print(uname())
print(name)


#Local variables get higher priority inside the function
name="Codegnan"
def uname():
    '''Global Scope'''
    name="Saketh"
    return f'{name} is in Vizag,Vijayawada and Hyderabad.'
print(uname())
print(name)

#Global Keyword ---> Used when we want to modify a global variable
#inside the function
count=15
def update():
    '''Global Keyword usage'''
    global count
    count=count+5 #Unbound Local Error so we need to use global keyword
    return f'Updated count is {count}'
print(update())
print(f'New Count is {count}')
values=[1,3,45]
values.append(count)
print(values)

#Non Local Scope --->Used in Nested Functions...Allows modifications of
#variables from the outer function

def outer():
    '''Outer Function'''
    count=10
    def inner():
        '''Inner Function'''
        nonlocal count
        count=count+15
        return f'Result from Inner function is {count}'
    print(inner())
    return f'Result from Outer function is {count}'
print(outer())


#LEGB ---->Local,Enclosing--->Global---->Built-in

len=45
a=['codegnan','python']
#print(len(a)) #Here we have used Built-in Function as Identifier it fails

#Functions are termed as First class Objects
#Pass By Value and Pass by Object Reference


#Pass by Value --> Immutable objects
#int,str,bool,float,tuple,complex,frozenset
#When Immutable Objects are passed to the function
#Donot effect the original value

def update(number):
    '''Pass by value usage'''
    number=15
    print("Inside Function:",number)
number=20
update(number)
print("Outside value is",number)
"""
def update(number):
    '''Pass by value usage'''
    return number*3
    #print("Inside Function:",number)
number=20
print(update(number))
print(update(25))              





































