# -*- coding: utf-8 -*-
"""
Created on Wed Jan 25 03:08:59 2023

@author: DELL
"""

# C:\yafi\Class XII\CS XII\files

# 1.Write a program to count the total number of words in a file.
f=open(r"C:\yafi\Class XII\CS XII\files\poem.txt", "r")
words=(f.read().split(" "))
print(len(words))


# 2.Write a program to count the total number of lines in a file.
f=open(r"C:\yafi\Class XII\CS XII\files\poem.txt", "r")
c=0
for line in f:
    c+=1
print(c)

f=open(r"C:\yafi\Class XII\CS XII\files\poem.txt", "r")
data=f.readlines()
print(len(data))
f.close()

#frequency




# 3.Write a program to read a file and copy the lines that start with a 
# particular character to another file
with open(r"C:\yafi\Class XII\CS XII\files\poem.txt", "r") as f:
    with open(r"C:\yafi\Class XII\CS XII\files\sub.txt", "w") as out:
        for line in f:
            if line[0]=='l':
                out.write(line)

	
# 4.Write a program to check whether two given strings are same or not using
# user defined function.
def strcheck(s1, s2):  
    if s1==s2:
        print("The two strings are the same")
    else:
        print("The two strings are not the same")

s1=input("Enter the first string: ")
s2=input("Enter the second string: ")
strcheck(s1,s2)

# 5.Write a program to print the largest and second largest element in a list
# using user defined function.

def large(l):
    l.sort()
    print("Largest= ", l[-1])
    print("Second Largest= ", l[-2])

l=eval(input("Enter the list: "))
large(l)

def large(l):
    x=max(l)
    l.remove(x)
    y=max(l)
    print("Largest= ",x)
    print("Second Largest= ",y)
l=[1, 2]
large(l)


# 6.Write a program to input a line of text and print the longest word using
# user defined function.

str=input("Enter the string: ")
words=str.split(" ")
longest=words[0]
for word in words:
    if len(word)>len(longest):
        longest=word
for word in words:
    if len(word)==len(longest):
        print(word)
print(words)

# 7.Create a dictionary with month names as keys and days as values. Write a
# program to print the months with 30 and 31 days separately in alphabetical order.
dict={"January":31, "February":29, "March":31, "April":30, "May":31, "June":30, "July":31, "August":31, "September":30, "October":31, "November":30, "December":31}
thirtyone=[]
thirty=[]
for i in dict:
    if dict[i]==31:
        thirtyone.append(i)
    elif dict[i]==30:
        thirty.append(i)
print("30 days: ", thirty)
print("31 days: ", thirtyone)


# 8.A binary file “student.dat” has structure 
# [Admission_Number, Name, Percentage]. Write a program to display the 
# count and details of students scoring above a particular %.
import pickle
f=open("student.dat", "rb")
count=0
for i in f:
    if i[2]>75:
        print(i)
        count+=1
print("Number of students scoring above 75%= ", count)
f.close()


# 9.A binary file “Book.dat” has structure [Book_No, Book_Name, Author, Price].
# Write a program to add a record and display the number of books of a given
# Author stored in the binary file.
import pickle
f=open("Book.dat", "rb+")
x=int(input("Enter the Book_No: "))
y=(input("Enter the Book_Name: "))
z=input("Enter the Author's Name: ")
w=float(input("Enter the Book's Price: "))
l=[x, y, z, w]
pickle.dump(l, f)
count=0
Auth=input("Enter the Author's name: ")
for i in f:
    if Auth==i[2]:
        count+=1
print("Number of books of", Auth, "=", count)


# 10.Write a program in python to delete a record from the table “Student” created in MySQL.

# 11.Write a program in python to update a record in the table “Student” created in MySQL.x