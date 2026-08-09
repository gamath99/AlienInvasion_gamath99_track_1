"""
Updated version of Alien Invasion
Gama MATHURIN
Alien invasion game consist of a multi level game where a ship have to destroy an alien fleet. 
The tutorial file and repo have been update in order to change the mechanics of the game. 
Main file to contain the GameStats class which is used to track game statistics.
7/26/2026
"""
from pathlib import Path
import json

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class GameStats():

    def __init__(self, game):  
        """Initialize statistics."""      
        self.game = game
        self.settings = game.settings
        self.max_score = 0
        self.init_saved_scores()  # Load saved scores from the JSON file
        self.reset_stats() 
        
    def init_saved_scores(self):
        self.path = self.settings.scores_file
        if self.path.exists() and self.path.stat.__sizeof__() > 80:
            contents = self.path.read_text()
            if not contents:
                print('file empty')
            scores = json.loads(contents)
            self.hi_score = scores.get('hi_score',0)
        else:
            self.hi_score = 0
            self.save_scores()
            # save the file 

    def save_scores(self):
        scores ={
            'hi_score': self.hi_score
        }
        contents = json.dumps(scores, indent = 4)
        try:
            self.path.write_text(contents)
        except FileNotFoundError as e:
            print(f'File Not Found: {e.value}')


    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.starting_ship_count
        self.score = 0 
        self.level= 1

    def update(self, collisions):
        """Update game statistics based on collisions."""
        # Update score
        self._update_score(collisions)

    
        # update max_score
        self._update_max_score()
        # update hi_score    
        self._update_hi_score()

    def _update_max_score(self):
        """Update the maximum score if the current score exceeds it."""
        if self.score > self.max_score:
            self.max_score = self.score
        #print(f'Max:{self.max_score}')
        
    def _update_hi_score(self):
        """Update the high score if the current score exceeds it."""
        if self.score > self.hi_score:
            self.hi_score = self.score
        #print(f'Hi:{self.hi_score}')
        

    def _update_score(self, collisions):
        """Update the score based on collisions."""
        for alien in collisions.values():
            self.score += self.settings.alien_points    
        #print(f'Basic:{self.score}')

    def update_level(self):
        """Update the level when the fleet is destroyed."""
        self.level += 1
        #print(self.level)