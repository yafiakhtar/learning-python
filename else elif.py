# -*- coding: utf-8 -*-
"""
Created on Thu Nov  4 09:56:11 2021

@author: DELL
"""

#greatest number in 3 numbers

num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
num3=int(input("Enter the third number: "))
if num1>num2:
    if num1>num3:
        print("First number is greatest.")
    else:
        print("third number is greatest.")
else:
    if num1>num2:
        print("First number is greater.")
    else:
        print("second number is greater.")



#----------------------------------------------------

#greatest number in 3 numbers

num1=int(input("Enter a number one : "))
num2=int(input("Enter a number two: "))
num3=int(input("Enter a number three: "))

if num1>num2 and num1>num3:
    print("First number is the greatest")
elif num2>num1 and num2>num3:
    print("Second number is the greatest")
elif num3>num1 and num3>num2:
    print("Third number is the greatest")

if num1==num2 or num2==num3 or num1==num3:
    if num1==num2 and num2==num3:
        print("All numbers are the same")
    elif num1==num2:
        print("First and Second numbers are the same")  
    elif num1==num3:
        print("First and Third numbers are the same")  
    elif num3==num2:
        print("Second and Third numbers are the same")


#---------------------------------------------------------------    


#check the no is odd or even
a=int(input("\nEnter the any integer number : "))
if a%2==0:
    print("\nThe number is EVEN")
else:
    print("\nThe number is ODD")


#---------------------------------------------------------------

#write a python program to print the double of number if number odd
#half of the number if it is even else zero if it is zero

a=int(input("\nEnter the any integer number : "))
if a==0:
    print("\nThe number is ZERO")
elif a%2==0:
    print("\nThe number is even number : ",a/2)
else:
    print("\nThe number is odd number : ",a*2)

#---------------------------------------------------------------

#write a python program to find whether the given number is 
#positive, negative or zero 

a=int(input("\nEnter the any integer number : "))
if a==0:
    print("\nThe number is ZERO")
elif a<0:
    print("\nThe number is positive integer : ")
else:
    print("\nThe number is negative integer : ")
    
    
#---------------------------------------------------------------

#write a Python program to check whether the given number is
#perfectly divisible by 3 and 7 or both

n=int(input("Enter the integer number: "))

if n%3==0 and n%7==0:
    print("nthe given number is perfectly divisible by 3 and 7")
else:
        print("nthe given number is NOT perfectly divisible by 3 and 7")
 
   
 #--------------------------------------------------------------
 
for a in range(0,10):
     print("My name is YAFi")
    
for a in '123':
    print("My name is YAFi")

    
#---------------------------------------------------------------

#write a program to print natural numbers till 10

for var in range(1,11):
    print(var, end='\n')
    
n=int(input("Enter the last number : "))
for var in range(n,n+1):
    print(var, end='\n')
    
#---------------------------------------------------------------

#write a program to print odd numbers till given number

n=int(input("Enter the last number : "))
for var in range(1,n+1,2):
    print(var, end=',')

#---------------------------------------------------------------

#write a program to print sum of natural numbers till given number

n=int(input("Enter the last number : "))
sum=0
for var in range(1,n+1):
    sum=sum+var
print("The sum of ",n,"natural numbers = ",sum)

#OR

n=int(input("Enter the last number : "))
sum=0
for var in range(1,n+1):
    sum=sum+var
print(var, end='+')
print('\b=',sum)

#---------------------------------------------------------------
 # Write a program to find factorial of a given number

n=int(input("Enter the number to find factorial : "))
fact=1
for var in range(1,n+1):
    fact=fact*var
print("Factorial of ",n," is = ",fact)


#---------------------------------------------------------------
#Write a program to find sum of series till given number
#Enter the number to find sum of series:5
#1+4+9+16+25= 55

n=int(input("Enter the number to find sum of series : "))
sum=0
for var in range(1,n+1):
    sum=sum+var*var
    print(var*var, end='+')
print('\b=',sum)
    
#Write a program to find sum of series till given number
#Enter the number to find sum of series:5
#1-4+9-16+25= 15

n=int(input("Enter the number to find sum of series : "))
sum=0
sign=1
p=1
for var in range(1,n+1):
    p=var*var*sign
    sum=sum+p
    if p>0:
        print(p,end='')
    else:
        print(p,end='+')
    sign=sign*-1
print(' \b= ',sum)
    
#---------------------------------------------------------------
 #multiplication table using for loop

n=int(input("Enter the number to generate table: "))
for num in range(1,11):
    print(n,'X',num,'=',num*n)

#---------------------------------------------------------------

#infinte loop

num=1
while num<=10:
    print("im better than you",end=' ')

#write your name 10 times
num=1
while num<=10:
    num=num+1
    print("YAFi")

#---------------------------------------------------------------

#print n natural numbers using while loop

n=int(input("Enter the last number : "))
num=1
while num<=n:
    print(num)
    num=num+1


#print n natural numbers using while loop

n=int(input("Enter the last number : "))
num=1
sum=0
while num<=n:
    sum=sum+num
    print(num)
    num=num+1
print('Sum of ',n, 'natural numbers =',sum)


#---------------------------------------------------------------

#print factorial of a number using while loop

n=int(input("Enter the number to find factorial : "))
fact=1

while n>0:
    fact=fact*n
    print(n,end='*')
    n=n-1
    print('\b=',fact)

#---------------------------------------------------------------

#write a program to generate a series
#1+x+x^2+x^3+x^4...........x^n

n=int(input("Enter the last number to find series: "))
x=int(input("Enter the value of x: "))
px=1
while n>0:
    print(px,end=' ')
    px=px*x
    n=n-1
    
    
#write a program to generate sum of series

n=int(input("Enter the last number to find series: "))
x=int(input("Enter the value of x: "))
px=1
sum=0
while n>0:
    print(px,end='+')
    sum=sum+px
    px=px*x
    n=n-1
print('\b=',sum)


#---------------------------------------------------------------

#write a program to generate odd/even number series

#even
n=int(input("Enter the last number to find series: "))
i=0
sum=0
while i<=n:
    print(i,end='+')
    sum=sum+i
    i=i+2
print('\b=',sum)

#odd
n=int(input("Enter the last number to find series: "))
i=1
sum=0
while i<=n:
    print(i,end='+')
    sum=sum+i
    i=i+2
print('\b=',sum)

#---------------------------------------------------------------

#write a program in python to sum odd and even number seperately

n=int(input("Enter the last number: "))
i=1
sumodd=0
sumeven=0
while i<=n:
    if i%2==0:
        sumeven=sumeven+i
    else:
        sumodd=sumodd+i
print('Sum of Odd Numbers = ',sumodd)
print('Sum of Even Numbers = ',sumeven)

    

#---------------------------------------------------------------

#nested loop

i=1
while i<=5:
    j=1
    while j<=5:
        print(i)
        j=j+1
    i=i+1
        
i=1
while i<=5:
    j=1
    while j<=5:
        print('i= ',i, 'j= ',j)
        j=j+1
    i=i+1

i=1
while i<=5:
    j=1
    while j<=5:
        print(j,end=',')
        j=j+1
    i=i+1
    print()
    
    
i=1
while i<=5:
    j=1
    while j<=i:
        print(j,end=',')
        j=j+1
    i=i+1
    print()

i=1
while i<=5:
    j=1
    while j<=5:
        print('*', end=' ')
        j=j+1
    i=i+1
    print()

i=1
while i<=i:
    j=1
    while j<=5:
        print(i,end=',')
        j=j+1
    i=i+1
    print()


i=1
while i<=5:
    j=1
    while j<=i:
        print(chr(j+64), end=' ')
        j=j+1
    i=i+1
    print()


i=1
while i<=5:
    j=1
    while j<=i:
        print(chr(i+64), end=' ')
        j=j+1
    i=i+1
    print()

#---------------------------------------------------------------

i=1
count=1
while i<=5:
    j=1
    while j<=i:
        print(count,end=' ')
        j=j+1
        count-count+1
    i=i+1
    print()


#---------------------------------------------------------------

#nested loop- using for 

for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=' ')
    print()
        
for i in range(1,6):
    for j in range(1,i+1):
        print(i,end=' ')
    print()

#---------------------------------------------------------------

for i in range(1,6):
    for j in range(1,i+1):
        print(chr(j+64),end=' ')
    print()

for i in range(1,900):
    print(chr(i+64),end=' ')
print()
#---------------------------------------------------------------

#break using for loop

# for i in range(1,100):
#     print(i,end =' ')
#     if i==50:
#         break
#     print(i)

#---------------------------------------------------------------

#

j=1
i=2
while j<=10:
    print(i," * ",j,)

#---------------------------------------------------------------



#---------------------------------------------------------------



#---------------------------------------------------------------



#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------

#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------




