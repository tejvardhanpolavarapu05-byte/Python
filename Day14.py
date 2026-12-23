"""
#range(stop) ---> takes by default minimum value as 0
for i in range(5):
    print(f'Value of i is {i}')

#range(start,stop) ---> You can mention start and stop postns(values)

for i in range(1,11):
    print(i,i**2)
    print('<-------->')


#range(start,stop,step)
for i in range(1,21,1):
    print(i)
for  i in range(1,21,2):
        print (i)


#print first 10 even numbers in reverse order
for i in range(10,0,-1):
    print(i)
  
#print 'A' to 'Z' in a singe line
for i in range(65,91):
    print(chr(i),end=' ')

names=['Akash','Kaushik','Vijay','Sanjay','Lokesh']
for name in names:
    print(name,end=' ')#this returns in horizontal order

for i in range(len(names)):
    print(names[i]) #names[0] --->Akash --->names[1] --->Kaushik

#ask input from user and get the sum of numbers as per input
   
Test-1:
4
10

Test-2:
6
21

Test-3:
-5
No Output

n=int(input("Enter the value: "))
if n>=0:
   result=0
for i in range(n+1):
    result=result+i
    print(f'Result of {i}  is {result}')
else:
    print("No Output")
"""

#Usecase: Checking daily workout app usage
work_log=[1,1,1,0,1,1,0]
#1 ----> workout done
#2 -----> workout missed
#Find the longest workout streak
longest_streak=0
current_streak=0
for day in work_log:
    print(day)
    if day==1:
        current_streak=current_streak+1
        if current_streak>longest_streak:
            longest_streak=current_streak
    else:
        current_streak=0
print(f'Longest Streak is {longest_streak}')














