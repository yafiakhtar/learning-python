# -*- coding: utf-8 -*-
"""
Created on Mon Dec  5 19:35:03 2022

@author: DELL
"""

#C:\yafi\Class XII\CS XII\files

from csv import reader
def csvreader():
    with open(r"C:\yafi\Class XII\CS XII\files\fh.csv","r") as f:
        data=reader(f)
        dt=list(data)
        for i in dt:
            print(i)


from csv import reader
def csv_reader():
    with open(r"C:\yafi\Class XII\CS XII\files\fh.csv","r") as f:
        data=reader(f)
        dt=list(data)
        for i in dt:
            print(i[0],"\t",i[1])


import csv
def csv__reader():
    f=open(r"C:\yafi\Class XII\CS XII\files\fh.csv","r")
    data=csv.reader(f,delimiter="|")
    for i in data:
        print(i)
    f.close()
    
csv_reader()

#write
import csv
f=open("C:\\yafi\\Class XII\\CS XII\\files\\fh.csv","a")
x=csv.writer(f)
x.writerow(['Name','class','section'])
f.close()


import csv
f=open("C:\\yafi\\Class XII\\CS XII\\files\\fh.csv","a",newline="\n")
x=csv.writer(f)
while True:
    n=input('name:')
    c=int(input('class:'))
    s=input('section:')
    x.writerow([n,c,s])
    ch=input("y/n?").lower()
    if ch=='y':
        print('*'*20)
    else:
        break
f.close()


       

