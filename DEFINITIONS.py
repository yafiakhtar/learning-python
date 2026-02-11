# -*- coding: utf-8 -*-
"""
Created on Thu Jun 15 14:19:41 2023

@author: DELL
"""
                #DEFINITIONS

'''

IDLE (Integrated Development and Learning Environment) is an integrated development environment (IDE) for Python.

Whitespace is simply a character that is used for spacing and has an “empty” representation. It refers to tabs and spaces 
in the context of Python (it also includes exotic Unicode spaces)


*import random ----> random.rand...

randint(a,b) : generate a random integer between a and b, inclusively.

randrange(a, b) : generate a random integer between a and b-1, inclusively.

random() : generate a float in the range (0 . . . 1).

random.choice(seq)
Return a random element from the non-empty sequence seq(list, tuple, range of numbers). If seq is empty, raises IndexError.

random.choices() method returns a list with the randomly selected element from the specified sequence.You can weigh
the possibility of each result with the weights parameter. k(optional) is the total elements you want returned. The 
sequence can be a string, a range, a list, a tuple or any other kind of sequence.

eg.     mylist = ["apple", "banana", "cherry"]
        print(random.choices(mylist, weights = [10, 1, 1], k=15)) 


*built-in functions

abs(x) Return the absolute value of a number.

all(iterable) Return True if bool(e) is True for each element e.

any(iterable) Return True if bool(e) is True for at least one element e.

chr(integer) Return a one-character string with the given Unicode code point.

divmod(x, y) Return (x // y, x % y) as tuple, if x and y are integers.

hash(obj) Return an integer hash value for the object (see Chapter 10).

id(obj) Return the unique integer serving as an “identity” for the object.

input(prompt) Return a string from standard input; the prompt is optional.

isinstance(obj, cls) Determine if obj is an instance of the class (or a subclass).

iter(iterable) Return a new iterator object for the parameter (see Section 1.8).

len(iterable) Return the number of elements in the given iteration.

map(f, iter1, iter2, ...) Return an iterator yielding the result of function calls f(e1, e2, ...)

for respective elements e1 ∈ iter1,e2 ∈ iter2,...

max(iterable) Return the largest element of the given iteration.

max(a, b, c, ...) Return the largest of the arguments.

min(iterable) Return the smallest element of the given iteration.

min(a, b, c, ...) Return the smallest of the arguments.

next(iterator) Return the next element reported by the iterator (see Section 1.8).

open(filename, mode) Open a file with the given name and access mode.

ord(char) Return the Unicode code point of the given character.

pow(x, y) Return the value xy (as an integer if x and y are integers);

equivalent to x y.

pow(x, y, z) Return the value (xy mod z) as an integer.

print(obj1, obj2, ...) Print the arguments, with separating spaces and trailing newline.

range(stop) Construct an iteration of values 0, 1,..., stop−1.

range(start, stop) Construct an iteration of values start, start+1,..., stop−1.

range(start, stop, step) Construct an iteration of values start, start+step, start+2 step,...

reversed(sequence) Return an iteration of the sequence in reverse.

round(x) Return the nearest int value (a tie is broken toward the even value).

round(x, k) Return the value rounded to the nearest 10−k (return-type matches x).

sorted(iterable) Return a list containing elements of the iterable in sorted order.

sum(iterable) Return the sum of the elements in the iterable (must be numeric).

type(obj) Return the class to which the instance obj belongs.



*files

fp.read( ) Return the (remaining) contents of a readable file as a string.

fp.read(k) Return the next k bytes of a readable file as a string.

fp.readline( ) Return (remainder of) the current line of a readable file as a string.

fp.readlines( ) Return all (remaining) lines of a readable file as a list of strings.

for line in fp: Iterate all (remaining) lines of a readable file.

fp.seek(k) Change the current position to be at the kth byte of the file.

fp.tell( ) Return the current position, measured as byte-offset from the start.

fp.write(string) Write given string at current position of the writable file.

fp.writelines(seq) Write each of the strings of the given sequence at the current
position of the writable file. This command does not insert
any newlines, beyond those that are embedded in the strings.

print(..., file=fp) Redirect output of print function to the file.



*Common exception classes in Python

Exception A base class for most error types

AttributeError Raised by syntax obj.foo, if obj has no member named foo

EOFError Raised if "end of file" reached for console or file input

IOError Raised upon failure of I/O operation (e.g., opening file)

IndexError Raised if index to sequence is out of bounds

KeyError Raised if nonexistent key requested for set or dictionary

KeyboardInterrupt Raised if user types ctrl-C while program is executing

NameError Raised if nonexistent identifier used

StopIteration Raised by next(iterator) if no element; see Section 1.8

TypeError Raised when wrong type of parameter is sent to a function

ValueError Raised when parameter has invalid value (e.g., sqrt(-5))

ZeroDivisionError Raised when any division operator used with 0 as divisor


*modules

array Provides compact array storage for primitive types.

collections Defines additional data structures and abstract base classes

involving collections of objects.

copy Defines general functions for making copies of objects.

heapq Provides heap-based priority queue functions (see Section 9.3.7).

math Defines common mathematical constants and functions.

os Provides support for interactions with the operating system.

random Provides random number generation.

re Provides support for processing regular expressions.

sys Provides additional level of interaction with the Python interpreter.

time Provides support for measuring time, or delaying a program







lambda: A lambda function can take any number of arguments, but can only have one expression.
eg.     x = lambda a : a + 10
        print(x(5))




'''