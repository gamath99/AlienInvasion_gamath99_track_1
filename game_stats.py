"""
Updated version of Alien Invasion
Gama MATHURIN
Alien invasion game consist of a multi level game where a ship have to destroy an alien fleet. 
The tutorial file and repo have been update in order to change the mechanics of the game. 
Main file to contain the GameStats class which is used to track game statistics.
7/26/2026
"""

class GameStats():

    def __init__(self, ship_limit):         
        self.ships_left = ship_limit