"""
#pass by reference  ---->When Mutable Objects (Lists,Sets,Dict) are passed into
#The Function,Changes inside the function affect the original object...

def update(items):
    '''We Will assume items as list'''
    items.append("Laptop")
cart=["Mobile","Watch"]
print(update(cart)) #returns None
print(cart) #Original list changes
#print(update("Saketh")) #Raises Attribute Error

#Dictionary Usage:---> Updating Profile
def update(profile):
    '''Usage of Dictionary'''
    profile['branch']="Vizag"
students={'names':['Sanjay','Akash']}
pfs_students={'batches':['PFS-VSP-007','PFS-VSP-006'],
                         'subjects':['Python','MySQL','Aptitude']}
update(students)
print(students)
update(pfs_students)
print(pfs_students)

#Pass by value--->Original data will not change,Immutable objects
#Pass by Object Reference ---> Original data will change,Mutable objects

#Built-in functions which are inbuilt in Python
#print(),len(),min(),max(),sorted(),int(),float(),bool(),complex(),str()
#list(),tuple(),set(),dict(),input(),eval()...


#print(dir(__builtins__)) #returns list of builtin functions and errors
#print(help(print))
#print(help(len))

#abs(),chr(),ord()
print(abs(-34)) #returns the absolute value of a numbers
print(chr(67))
print(ord('@')) #returns the ASCII value
data=[24,56,78,0]
print(any(data))#any()----> compares bool(x) for any values ---->True
print(all(data))#all() ----> needs all values to be present
print(all(None))
print(all[None])
print(bin(6)) #returns binary object

print(help(enumerate))

data=["Akash","Ajay","Sanjay"]
c=dict(enumerate(data)) #by default it creates a counter object
print(c)

d=dict(enumerate(data,1))
print(d)
"""
#zip-----> It Combines multiple collections into a single collection
data=["Sanjay","Akash","Vijay","Ajay","Bharath"]
marks=[25,20,23,21,18]
f=dict(zip(data,marks)) #zip checks for length matching
print(f)
                 















