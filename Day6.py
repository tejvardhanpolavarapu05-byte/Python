"""
Tokens,Datatypes (Numeric,Boolean,NoneType,Sequences (str,lists,tuples,sets,frozensets,mapping objects (dicts)) Typecasting
Operators
Input Formatting/Output Formatting

#Input Formatting ---> input()

#Usage of input()
#We can pass any type of object as input  ----> result is in only string

name = input("Enter the name:")
print(name)
print(type(name))

#Integer Input ---> int() ---> if you mismatch value ---> ValueError
roll_number = int(input("Enter the Roll Number:"))
print(roll_number)
print(type(roll_number))

#Float Input ---> float() --->we can pass either integer / decimal value --->float
marks = int(input("Enter the Marks:"))
print(marks)
print(type(marks))

#Group of strings (Multiple values as strings)
#Space Separated
names=input().split() #no need of prompt (Competetive Coding Platforms)
names = input("Enter the names:").split()
print(names)
print(type(names))

#Comma Separated Values
subjects = input("Enter the subjects:").split()
print(subjects)
print(type(subjects))

#Multiple values (more than one)strings -->result is always string
#make sure to match arguments
name,batch=input("Enter the details:").split()
print(name)
print(batch)

#Multiple integer values
#we will use map
order_id,cost = map(int,input().split())
print(order_id)
print(cost)

#We want to take subjects marks
py_marks,ap_marks,ss_marks,sql_marks=map(float,input().split())
print(py_marks,ap_marks,ss_marks,sql_marks)

#Group of Integers,float values

stu_marks=list(map(int,input("Enter the marks:").split(',')))
print(stu_marks)

discounts=list(map(float,input("Enter the discounts:").split(',')))
print(discounts)

#Accept the cost of selling the product from user and also the original cost
#of the product and determine the profit/loss amount for the user

original_amount = float(input("Enter the original amount:"))
selling_amount=float(input("Enter the selling amount:"))
profit=selling_amount - original_amount
print(profit)

#Set of Integers
#Set of Float values -->replace int with float
ids = set(map(int,input("Enter the IDS:").split(',')))
print(ids)
print(type(ids))

#Passing list() as input using eval()
#You can directly pass same as list,tuple,set data as it is
list_data=eval(input("Enter the values:"))
print(list_data)
print(len(list_data))
tuple_data=eval(input("Enter the tuple values:"))
print(tuple_data)
print(len(tuple_data))
set_data=eval(input("Enter the set values"))
print(set_data)
print(len(set_data))

#passing dict data using eval
stu_details=eval(input("Enter the data:"))
print(stu_details)

#So using eval() You can pass any type of data
#Output Formatting ---> print()
a,b,c=map(str,input("Enter the names:").split())
print(a,b,c)
#now we will use sep
print(a,b,c,sep="___")
print(a,b,c,sep=":",end='\t')
print("Saketh","Vizag",end=" ")
print(34,4.5)
"""

#1) Using commas in print()
name="codegnan";branch="Vizag";batch='PFS-VSP-007'
print(name,"is in",branch)
print(batch,"belongs to",branch,"branch")

#2) Using %(modulus) formatting --->Old Style C Programming
#%d --->integers,%f --->float,%s --->strings
age=32
price=45.256
place="Vizag"
print("Age=%d | Price=%f | Place=%s"%(age,price,place))
print("Price is %.f"%price) #in this case complete decimal part is wiped off
print("Price is %.2f"%price)#rounding off to two decimals







