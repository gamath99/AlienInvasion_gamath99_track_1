import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from alien_Invasion_gamath99_track_1.alien_fleet import AlienFleet

class Alien(Sprite):
    """A class to manage aliens in the game."""
    
    def __init__(self, fleet: 'Alienfleet', x:float, y:float):
        """Create an alien object on the right side of the screen."""
        super().__init__()              
        self.game = game = fleet.game
        self.screen = fleet.game.screen
        self.boundaries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings

        self.image = pygame.image.load(self.settings.alien_file)
        self.image = pygame.transform.scale(self.image, 
            (self.settings.alien_w, self.settings.alien_h)
            )

        self.image = pygame.transform.flip(self.image, True, False)  # rotate the alien image horizontally

        # Create an alien rect at (0, 0) and then set correct position.
        self.rect = self.image.get_rect()
        self.rect.x = int(x)
        self.rect.y = int(y)

        self.x = float(self.rect.x)  # Store the alien's position as a decimal value.
        self.y = float(self.rect.y)  # Store the alien's position as a decimal value.
        
        
    

    def update(self):
           
        """Move the alien down the screen."""
       
        """Move the bullet up the screen."""
        temp_speed = self.settings.fleet_speed

        if self.check_edges():
            self.settings.fleet_direction *= -1
            self.x -= self.settings.fleet_drop_speed # alien drops down when it hits the top or bottom edge of the screen

        self.y += temp_speed * self.settings.fleet_direction
        self.rect.y = self.y  # Update the rect position.
        self.rect.x = self.x  # Update the rect position.

    def check_edges(self):
        """Return True if alien is at edge of screen."""
        if self.rect.top <= self.boundaries.top or self.rect.bottom >= self.boundaries.bottom:
            return True
        
        return(self.rect.top <= self.boundaries.top  or self.rect.bottom >= self.boundaries.bottom
            )
        
        
    def draw_alien(self):
        """Draw the alien to the screen."""
        self.screen.blit(self.image, self.rect)