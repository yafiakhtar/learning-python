#Q1 Write a program to count the total number of words in a file.
f=open("test.txt", "r")
words=(f.read().split(" "))
print(len(words))


#Q2 Write a program to count the total number of lines in a file.
f=open("test.txt", "r")
c=0
for line in f:
    c+=1
print(c)


#Q3 Write a program to count the frequency of the given words in a file.
def word_frequency(file):
    frequency = {}
    with open(file, 'r') as f:
        for line in f:
            words = line.split()
            for word in words:
                if word in frequency:
                    frequency[word] += 1
                else:
                    frequency[word] = 1
    return frequency

print(word_frequency("file.txt"))


#Q4 Write a program to count the number of vowels and consonants in a file.
def count_vowels_consonants(file):
    vowels = 'AEIOUaeiou'
    consonants = 'BCDFGHJKLMNPQRSTVWXYZbcdfghjklmnpqrstvwxyz'
    vowels_count = 0
    consonants_count = 0
    with open(file, 'r') as f:
        text = f.read()
        for char in text:
            if char in vowels:
                vowels_count += 1
            elif char in consonants:
                consonants_count += 1
    return (vowels_count, consonants_count)

print(count_vowels_consonants("file.txt"))


#Q5 Write a program to count the number of uppercase, lowercase, digits and special characters in a file.
def count_characters(file):
    uppercase = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    lowercase = 'abcdefghijklmnopqrstuvwxyz'
    digits = '0123456789'
    special_characters = '!@#$%^&*()_+-=[]{}|;:\'",.<>/?\\'
    uppercase_count = 0
    lowercase_count = 0
    digit_count = 0
    special_character_count = 0
    with open(file, 'r') as f:
        text = f.read()
        for char in text:
            if char in uppercase:
                uppercase_count += 1
            elif char in lowercase:
                lowercase_count += 1
            elif char in digits:
                digit_count += 1
            elif char in special_characters:
                special_character_count += 1
    return (uppercase_count, lowercase_count, digit_count, special_character_count)

print(count_characters("file.txt"))



#Q6 Write a program to read a file and copy the lines that start with a particular character to another file
with open("test.txt", "r") as f:
    with open("out.txt", "w") as out:
        for line in f:
            if line[0]=='l':
                out.write(line)

	
#Q7 Write a program to check whether two given strings are same or not using user defined function.
def strcheck(s1, s2):

    s1=input("Enter the first string: ")
    s2=input("Enter the second string: ")
    if s1==s2:
        print("The two strings are the same")
    else:
        print("The two strings are not the same")


#Q8 Write a program to print the largest and second largest element in a list using user defined function.
def largest(x):
    x.sort()
    print("Largest= ", x[-1])
def seclargest(x):
    x.sort()
    print("Second Largest= ", x[-2])
l=eval(input("Enter the list: "))
largest(l)
seclargest(l)


#Q9 Write a program to input a line of text and print the longest word using user defined function.
str=input("Enter the string: ")
words=str.split(" ")
longest=words[0]
for word in words:
    if len(word)>len(longest):
        longest=word
for word in words:
    if len(word)==len(longest):
        print(word)


#Q10 Create a dictionary with month names as keys and days as values. Write a program to print the months with 30 and 31 days separately in alphabetical order.
dict={"January":31, "February":29, "March":31, "April":30, "May":31, "June":30, "July":31, "August":31, "September":30, "October":31, "November":30, "December":31}
one=[]
thirty=[]
for i in dict:
    if dict[i]==31:
        one.append(i)
    elif dict[i]==30:
        thirty.append(i)
print("30 days: ", thirty)
print("31 days: ", one)


#Q11 Write a program to implement a stack using list data-structure and perform push and display operation.
stack = []

def push(element):
    stack.append(element)

def display():
    return stack

push(1)
push(2)
push(3)
print(display())


#Q12 Write a program to implement a stack using list data-structure and perform pop and display operation
stack = []

def push(element):
    stack.append(element)

def pop():
    if len(stack) > 0:
        return stack.pop()
    else:
        return None

def display():
    return stack

push(1)
push(2)
push(3)
pop()
print(display()) # Output: [1, 2]


#Q13 A binary file “student.dat” has structure [Admission_Number, Name, Percentage]. Write a program to display the count and details of students scoring above a particular %.
import pickle
f=open("student.dat", "rb")
count=0
for i in f:
    if i[2]>75:
        print(i)
        count+=1
print("Number of students scoring above 75%= ", count)
f.close()


#Q15 A binary file “Book.dat” has structure [Book_No, Book_Name, Author, Price]. Write a program to add a record and display the number of books of a given Author stored in the binary file.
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

#Q16 Write a program in python to display all the records of table “Student” created in MySQL.
import mysql.connector

def display_student_records():
    connection = mysql.connector.connect(
        host="hostname",
        user="username",
        password="password",
        database="database"
    )
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Student")
    records = cursor.fetchall()
    for record in records:
        print(record)
    cursor.close()
    connection.close()

display_student_records()


#Q17 Write a program in python to insert a record into the table “Student” created in MySQL.
import mysql.connector

def insert_student_record(student_id, name, age, course):
    connection = mysql.connector.connect(
        host="hostname",
        user="username",
        password="password",
        database="database"
    )
    cursor = connection.cursor()
    sql = "INSERT INTO Student (student_id, name, age, course) VALUES (%s, %s, %s, %s)"
    values = (student_id, name, age, course)
    cursor.execute(sql, values)
    connection.commit()
    cursor.close()
    connection.close()

insert_student_record(1, "kuch bhi", 20, "Computer Science")

#Q18 Write a program in python to delete a record from the table “Student” created in MySQL.
import mysql.connector

def delete_student_record(student_id):
    connection = mysql.connector.connect(
        host="hostname",
        user="username",
        password="password",
        database="database"
    )
    cursor = connection.cursor()
    sql = "DELETE FROM Student WHERE student_id = %s"
    values = (student_id,)
    cursor.execute(sql, values)
    connection.commit()
    cursor.close()
    connection.close()

student_id = int(input("Enter the student id to delete: "))
delete_student_record(student_id)


#Q19 Write a program in python to update a record in the table “Student” created in MySQL
import mysql.connector

def update_student_record(student_id, name, age, course):
    connection = mysql.connector.connect(
        host="hostname",
        user="username",
        password="password",
        database="database"
    )
    cursor = connection.cursor()
    sql = "UPDATE Student SET name = %s, age = %s, course = %s WHERE student_id = %s"
    values = (name, age, course, student_id)
    cursor.execute(sql, values)
    connection.commit()
    cursor.close()
    connection.close()

student_id = int(input("Enter the student id to update: "))
name = input("Enter the student name: ")
age = int(input("Enter the student age: "))
course = input("Enter the student course: ")
update_student_record(student_id, name, age, course)