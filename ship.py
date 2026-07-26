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
        self.screen_rect = self.screen.get_rect()
        

        # Load the ship image and get its rect.
        self.image = pygame.image.load(self.settings.ship_file)
        self.image = pygame.transform.scale(self.image, 
            (self.settings.ship_w, self.settings.ship_h)
            )
        self.image = pygame.transform.rotate(self.image, -90) # Rotated the ship clockwise to the left side 

        self.rect = self.image.get_rect()
        
        # Start each new ship on the left center of the screen.
        self.rect.midleft = self.screen_rect.midleft

    def draw(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)