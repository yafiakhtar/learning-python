# -*- coding: utf-8 -*-
"""
Created on Sat May 14 14:58:59 2022

@author: DELL

"""
#C:\yafi\Class XII\CS XII\files\intro.txt

myFile=open(r'C:\yafi\Class XII\CS XII\files\intro.txt',"r")
for line in myFile:
    print(line)


myFile=open(r'C:\yafi\Class XII\CS XII\files\intro.txt',"r")
s=myFile.readline()
print(s)


myFile=open(r'C:\yafi\Class XII\CS XII\files\intro.txt',"r")
str=myFile.read()
size=len(str)
print("Size of the given file is:", size,"bytes")


myFile=open(r'C:\yafi\Class XII\CS XII\files\intro.txt',"r")
line=myFile.readlines()
linecount=len(line)
print("Number of lines in the file is:",linecount)

#WRONG
# myFile=open(r'C:\yafi\Class XII\CS XII\files\intro.txt',"r")
# ch=" "
# vcount=0
# ccount=0
# while ch:
#     ch=myFile.read(1)
#     if ch in ['a','A','e','E','i','I','o','O','u','U']:
#         vcount=vcount+1
#     else:
#         ccount=ccount+1
# print("Vowels in the file: ",vcount)
# print("Consonants in the file: ",ccount)
# myFile.close()
# print(len(x))


f=open(r'C:\yafi\Class XII\CS XII\files\intro.txt',"r")
x=f.read()
print(x)
print()
print("Total Number of Characters in the file: ",len(x))
vcount=ccount=ocount=0
for i in x:
    if i.isalpha():
        if i in 'aAeEiIoOuU':
            vcount+=1
        else:
            ccount+=1
    else:
        ocount+=1
print("Vowels in the file: ",vcount)
print("Consonants in the file: ",ccount)
print("Other Characters in the file: ",ocount)
f.close()


fi=open(r'C:\Users\DELL\.ipython\firstFile.txt',"r")
fi.seek(21)
print(fi.readline())
print(fi.tell())
print(fi.read())
fi.close()


num=0
f=open(r'C:\Users\DELL\.ipython\firstFile.txt',"rt")
N=f.read()
M=N.split()
for x in M:
    if x=="Me" or x=="My":
        print(x)
        num=num+1
f.close()
print("Count of Me/My:",num)
