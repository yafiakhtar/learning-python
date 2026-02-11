# -*- coding: utf-8 -*-
"""
Created on Thu Jun 15 12:55:31 2023

@author: DELL
"""

#ROCK PAPER SCISSORS

import random


while True:
    print('''
          COMPUTER'S TURN: 
          [R]-ROCK [P]-PAPER [S]-SCISSORS
          COMPUTER IS DECIDING...
          ''')
    comp_rand = random.randint(1, 3)
    if comp_rand == 1:
        comp = 'R'
    elif comp_rand == 2:
        comp = 'P'
    elif comp_rand == 3:
        comp = 'S'
         
    print('''
          PLAYER'S TURN:
          [R]-ROCK [P]-PAPER [S]-SCISSORS
          CHOOSE YOUR MOVE!!!
          ''')
    print()
    play = input(           )
    
    if play == 'R' and comp == 'R':
        print('''
              COMPUTER CHOSE ROCK.
              ITS A DRAW!!!!!
              ''')
    elif play == 'R' and comp == 'P':
        print('''
              COMPUTER CHOSE PAPER.
              COMPUTER WINS!!!!!
              ''')
    elif play == 'R' and comp == 'S':
        print('''
              COMPUTER CHOSE SCISSOR.
              PLAYER WINS!!!!!
              ''')
    elif play == 'P' and comp == 'R':
        print('''
              COMPUTER CHOSE ROCK.
              PLAYER WINS!!!!!
              ''')
    elif play == 'P' and comp == 'P':
        print('''
              COMPUTER CHOSE PAPER.
              ITS A DRAW!!!!!
              ''')
    elif play == 'P' and comp == 'S':
        print('''
              COMPUTER CHOSE SCISSOR.
              COMPUTER WINS!!!!!
              ''')
    elif play == 'S' and comp == 'R':
       print('''
             COMPUTER CHOSE ROCK.
             COMPUTER WINS!!!!!
             ''')
    elif play == 'S' and comp == 'P':
        print('''
              COMPUTER CHOSE PAPER.
              PLAYER WINS!!!!!
              ''')
    elif play == 'S' and comp == 'S':
        print('''
              COMPUTER CHOSE SCISSOR.
              ITS A DRAW!!!!!
              ''')


    print("DO YOU WANT TO CONTINUE PLAYING(Y/N)")
    ch = input()
    if ch == 'Y':
        continue
    elif ch == 'N':
        break
