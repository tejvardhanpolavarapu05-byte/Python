"""
Star Pyramid Pattern:
           *
          * *
         **  *
        ***   *
       ****    *
        

n=int(input("Enter a Value:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        #print(i,j,end=" ")
        if j <=n-i:
            #print(i,j)
            print(" ",end="")
        else:
            print("*",end=" ")
    print()
"""
n=int(input("Enter a Value: "))
#upper part
for i in range(n):
    print(" "*(n-i-1)+"* "*(i+1))
#lower part
for i in range(n):
    print(" "*(i-1)+"* "*(n-i-1))

























