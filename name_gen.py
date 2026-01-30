"""
Fantasy Name Generator
Generates a randome fantasy name with a title
Ryan Adkins 
1/29/26
"""
import random

run = True

name = ["1", "2", "3", "4", "5"]
title = ["a", "b", "c", "d", "e"]

while run == True:
    print (f"{random.choice(name)}, {random.choice(title)}")
    answer = input("Would you like another name? (y/n): ")
    if answer.lower() != "y":
        run = False