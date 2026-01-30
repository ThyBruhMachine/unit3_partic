"""
Fantasy Name Generator
Generates a randome fantasy name with a title
Ryan Adkins 
1/29/26
"""
import random

run = True

name = []
title = []

while run == True:
    print (f"{name(random.choice(name))}, {title(random.choice(title))}")
    answer = input("Would you like another name? (y/n): ")
    if answer.lower() != "y":
        run = False