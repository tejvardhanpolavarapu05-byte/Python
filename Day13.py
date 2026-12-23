"""
n=int(input("Enter the Sales: "))
if n>1000:
   print("Best Seller")
else:
    print("No Output")


Raining=bool(input())
print(type(Raining))
if Raining:
    print("Extra Rain Charges Applied")
else:
    print("No Output") #We will get this when we dont pass any input



Order=int(input("Order: "))
if Order<=99:
    print(f"Final Bill Amount: {Order+30}")
else:
    print(f"Final Bill Amount: {Order}")
    print("Free Delivery")



Budget=int(input("Budget: "))
if Budget>10000:
           print("Plan: Trip")
elif Budget>5000:
           print("Plan: Resort Stay")
elif Budget>3000:
           print("Plan: Movie and Dinner")
elif Budget>1000:
           print("Plan: Cafe and Shopping")
elif Budget>500:
           print("Plan: Street Food and Park Visit")
else:
    print("Plan: Stay Home")

#Repetition Statements (Loops) ---> Loops helps us in automating repetitive
#tasks ---> for,while
#Usage of for: --->It is used mainly to iterate within in lists,strings,
#ranges..

Syntax:
for <temp> in collection/range:
    statement(s)...
    ......
    ......
   
marks=[25,20,21,19,10,12]
#Marks can be Dynamic
marks = list(map(int,input("Enter the marks:").split(',')))
total=0
for mark in marks:
    #print(i)  #it traverses within the loop
    #we need to update total with each mark
    total=mark+total #total +=mark
    print(total)
print(f'Total marks are:{total}')
print(f'Avg marks are:{total/len(marks)}')

subject=input("Enter the subject:")
for i in subject:
    print(i)

details={'ids':[121,123,125],
         'marks':[25,20,21]}
for data in details:
    print(data)
for data in details.values():
    print(data)
for key,value in details.items():
    print(key,value)
 """













