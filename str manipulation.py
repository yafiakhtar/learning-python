# -*- coding: utf-8 -*-
"""
Created on Wed Nov 17 11:53:23 2021

@author: DELL
"""

st='YAFi'
print(st)
for s in st:
    print(s, end='-')


#printing reverse of string 

st='YAFi'
print(st)
print('The Reverse of name is : ')
for s in range (-1,-len(st)-1,-1):
    print(st[s], end='')
    
#string operations [concatination]

firstname='MOHAMMAD YAFI '
lastname='AKHTAR'
print('Your first name : ',firstname)
print('Your last name : ',lastname)
fullname=firstname+lastname
print('Your full name : ',fullname)


firstname=input("Enter your first name :")
lastname=input("Enter your last name :")
print('Your first name : ',firstname)
print('Your last name : ',lastname)
fullname=firstname+lastname
print('Your full name : ',fullname)


#string operations [repetition]

# randomword='nom'
# print(randomword*2)
# print('randomword'*2)
# print(randomword*10)

Name='YAFi'
print(Name*2)
print('Name'*2)
print(Name*5)
print('ABCD'+'abcd')

#TypeError: can't multiply sequence by non-int of type 'str'
print('ABCD'*'abcd')
print(Name*5.5)


#string operations [membership & slicing]

name='Mohammad Yafi Akhtar'
print('Yafi' in name)
print('Yafi' not in name)
print('a' in name)

#write a program to find substring in main string
str=input("Enter your String :")
substr=input("Enter Sub String to be searched :")
if substr in str:
    print('Sub String found in Main String')
else:
    print('Sub String not found in Main String')


#string operations [slicing]

str='Mohammad Yafi Akhtar'
print(str)
print(str[0])
print(str[2])
print(str[-1])
print(str[2:])
print(str[2:-2])
print(str[-2:])
print(str[-5:-2:1])
print(str[-2:-5:-1])
print(str[::-1])

#built in function

Name='Mohammad Yafi Akhtar'
str="international indian school"

#len()
print('Length of String is : ', len(str))

#capitalize()
print('Capital of String is : ', str.capitalize())

#title()
print('Title case of String is : ', str.title())
print('Title case of String is : ', Name.title())

#lower()
print('Lower case of String is : ', str.lower())
print('Lower case of String is : ', Name.lower())

#upper()
print('upper case of String is : ', str.lower())
print('upper case of String is : ', Name.lower())

#count(str)
#count(str,start,end)
print('Count SubString "i" in String is : ',str.count('i'))
print('Count SubString "i" and "n" in String is : ',\
      str.count('i')+str.count('n'))
print('Count SubString "in" in String is : ',str.count('in'))
print('Count SubString "n" in String is : ',str.count('n'))






