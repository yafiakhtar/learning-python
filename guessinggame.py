# -*- coding: utf-8 -*-
"""
Created on Thu Jun 15 14:15:00 2023

@author: DELL
"""

import random
GUESSESALLOWED = 7
def main () :
    n = random . randint (1 , 99)
    guesses = 0
    while guesses < GUESSESALLOWED :
        guess = int( input (" Enter an integer 1 to 99: " ))
        if guess < 1 or guess > 99:
            print ( " That ’s an illegal guess . Try again !" )
        elif guess == n:
            print ( " Congratulations ! You took " , \
                   guesses + 1, " guesses ! " )
            return
        elif guess < n:
            print ( " Guess is too low . Try again !" )
        else :
            print ( " Guess is too high . Try again !" )
            guesses += 1
    print ( " Whoops ! You took too many guesses ." , \
    " The answer was " , n )
    
main ()
