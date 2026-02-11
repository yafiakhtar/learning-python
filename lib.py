# -*- coding: utf-8 -*-
"""
Created on Sun Dec 11 18:44:13 2022

@author: DELL
"""
#current day and days remainig 
import datetime
td=0
now=datetime.datetime.now()
print(now.day)
if now.month==2:
    td=28
elif now.month in(1,3,5,7,8,10,12):
    td=31
else:
    td=30
print(td-now.day)


cm=int(input("Enter height in cm= "))
ft=cm//30
rcm=cm%30
inches=rcm*0.393701
print("Height is" ,ft,"foot",round(inches),"inches")


print(5%2)
