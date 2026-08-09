"""
Updated version of Alien Invasion
Gama MATHURIN
Alien invasion game consist of a multi level game where a ship have to destroy an alien fleet. 
The tutorial file and repo have been update in order to change the mechanics of the game. 
main file to contain the Ship class which is used to create and manage the ship in the game.
7/26/2026
"""
import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from arsenal import Arsenal 

class Ship:
    """A class to manage the ship."""
        
    def __init__(self, game: 'AlienInvasion', arsenal:'Arsenal'):

        """Initialize the ship and set its starting position."""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = self.screen.get_rect()
        

        # Load the ship image and get its rect.
        self.image = pygame.image.load(self.settings.ship_file)
        self.image = pygame.transform.scale(self.image, 
            (self.settings.ship_w, self.settings.ship_h)
            )
        self.image = pygame.transform.rotate(self.image, -90) # Rotated the ship clockwise to the left side 

        self.rect = self.image.get_rect()
        
        # Start each new ship on the left center of the screen.
        self.moving_up = False  
        self.moving_down = False
        self._center_ship()  # Store a decimal value for the ship's vertical position
        self.arsenal = arsenal 

    def _center_ship(self):
        """Center the ship on the left side of the screen."""
        self.rect.midleft = self.boundaries.midleft
        # Replace the vertical movement to an horizontal movement variables 
        self.y = float(self.rect.y)# Reference to the ship's arsenal for firing bullets


    def update(self):
        """Update the ship's vertical position based on movement flags."""
        #updating the position of the ship 
        self._update_ship_movement()
        self.arsenal.update_arsenal()  # Update the position of bullets in the arsenal


    def _update_ship_movement(self):
        """Update the ship's vertical position based on movement flags."""
        temp_speed = self.settings.ship_speed

        if self.moving_up and self.rect.top > 0:
            self.y -= temp_speed
        if self.moving_down and self.rect.bottom < self.boundaries.bottom:
            self.y += temp_speed # Update rect object from self.x

        self.rect.y = self.y 


    def draw(self):
        """Draw the ship at its current location."""
        self.arsenal.draw()  # Draw all bullets in the arsenal
        self.screen.blit(self.image, self.rect)

    def fire(self):
        """Fire a bullet if limit not reached yet."""
        return self.arsenal.fire_bullet()
    
    
    def check_collisions(self, other_group):
        """Check whether the ship collides with any alien."""
        for alien in other_group:
                if self.rect.colliderect(alien.rect):                                                             
                    return True
        
        return False

    
                
                
                
            