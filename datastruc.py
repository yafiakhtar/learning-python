# -*- coding: utf-8 -*-
"""
Created on Mon Dec 12 18:02:09 2022

@author: DELL
"""

a=[]

def push(a):
    n=int(input("Enter an Element:"))
    a.append(n)
    print("Element is Added")

def pop(a):
    if a==[]:
        print("Stack is Empty")
    else:
        print("Element Popped is: ",a.pop())
        
def display(a):
    if a==[]:
        print("Stack is Empty")
    else:
        for i in range (len(a)-1,-1,-1):
            print(a[i])

while True:
    print("1. Add an Element")
    print("2. Pop an Element")
    print("3. Display the Elements")
    print("4. Exit")
    ch=int(input("Enter your Choice:"))
    if ch==1:
        push(a)
    elif ch==2:
        pop(a)
    elif ch==3:
        display(a)
    elif ch==4:
        break
    else:
        print("Invalid Choice")
        
        
