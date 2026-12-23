"""
Built-in functions ----> Functions which are inbuilt in Python
abs(),any(),all(),bin(),bool().......

dir(__builtins__)  ---->enumerate(),zip()
"""
details=['Codegnan','Saketh','PFS-VSP-007']
"""
0: Codegnan
1: Saketh
2: PFS-VSP-007

for i in details:
    print(details.index(i),':',i)

for i in range(len(details)):
    print(i,':',details[i])
"""
"""
for i,j in enumerate(details):
    print(f'{i}:{j}')

#enumerate() will create a counter object for an iterable
#zip() will combine multiple iterables into a single iterable

data=['Ajay','Sai','Sanjay']
marks=(20,25,24)
#place=('Vizag','Vjwda','Hyd')
details=dict(zip(data,marks))#if we take one more iterable it raises
#ValueError
print(details)

#eval() ----> You can take any input ----> dict
salaries=eval(input("Enter the Salaries:"))
print(salaries)
print(salaries)
print(type(salaries))

print(int(4.56))
print(round(4.56)) #round() it will round off to next decimals
print(round(4.467,2))

#Functions is termed as First Class Object
#Recursive Functions  ------> A function calling itself,where it makes the
#smaller problem is broken into multiple times...
#depends om two cases ----> Base Case(it indicates when to stop recursion)
                                             #Recursive case (it makes the problem to be repeated)

#Suitable for Tree Structures,Graph Traversal
Syntax:
def function():
        if base_condition:
           return
        function() #we write our recursive function()
function()

#Factorial Approach using Recursion

def factorial(n):
    '''Recursive Approach'''
    if n==0 or n==1:
        return 1
    elif n<0:
        return "No -ve values only +ve values to be accepted"
    else:
        return n*factorial(n-1)
n=int(input("Enter a value:"))
print(factorial(n))
"""
#Sum of Natural Numbers using recursive logic
#5--->15      #1+2+3+4+5
def sum(n):
    '''Recursive Approach'''
    if n==0 or n==1:
        return 1
    elif n<0:
        return "No -ve values only +ve values to be accepted"
    else:
        return n+sum(n-1)
n=int(input("Enter a value:"))
print(sum(n))


"""
Task: Build a Simple Choice Chooser:
---------WELCOME TO GAME-----------------
1 ---->  Recursion Logic Factorial
2 ----> Sum of Natural Numbers (Recusrion)
3 ----> BMI Calculation
4 -----> Fibonacci Series
5 -----> ATM Usecase
any other number ----> only enter 1-5
Q ----> Quit
"""
           















     


















