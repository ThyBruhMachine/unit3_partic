"""
Fantasy Name Generator
Generates a random fantasy name with a title
Ryan Adkins 
1/29/26
"""
import random

run = True

name = ["Igridel", "Starsere", "Solanix", "Nayr", "Thalor", "Virel", "Zanther", "Kyros", "Lunara", "Draxis"]
title = ["the Unmaker", "the Forever", "the Sage", "the Warrior", "the Shadow", "the Brave", "the Cunning", "the Swift", "the Bold", "the Just"]

while run == True:
    print (f"{random.choice(name)}, {random.choice(title)}")
    answer = input("Would you like another name? (y/n): ")
    if answer.lower() != "y":
        run = False