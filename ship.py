import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Ship:
    """A class to manage the ship."""
        
    def __init__(self, game: 'AlienInvasion'):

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
        self.rect.midleft = self.boundaries.midleft
        # Replace the vertical movement to an horizontal movement variables 
        self.moving_up = False  
        self.moving_down = False
        self.y = float(self.rect.y)  # Store a decimal value for the ship's horizontal position


    def update(self):
        """Update the ship's vertical position based on movement flags."""
        #updating the position of the ship 
        temp_speed = self.settings.ship_speed

        if self.moving_up and self.rect.top > 0:
            self.y -= temp_speed
        if self.moving_down and self.rect.bottom < self.boundaries.bottom:
            self.y += temp_speed

        self.rect.y = self.y  # Update rect object from self.x

    def draw(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)