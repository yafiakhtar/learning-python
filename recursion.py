# -*- coding: utf-8 -*-
"""
Created on Thu Jun 15 11:06:11 2023

@author: DELL
"""
#factorial using for loop
n=int(input())
f=1
for i in range(1,n+1):
    f=f*i
print(f)


#factorial using [recursion- a function which calls itself]
def factorial(n):
    if n==1 or n==0:
        return 1
    else:
        return n * factorial(n-1)
    
factorial(100)


#sum of n natural numbers using recursive function
def sumofnat(n):
    if n==1:
        return 1
    else:
        return n + sumofnat(n-1)

sumofnat(10)
