"""
Updated version of Alien Invasion
Gama MATHURIN
Alien invasion game consist of a multi level game where a ship have to destroy an alien fleet. 
The tutorial file and repo have been update in order to change the mechanics of the game. 
Main file to contain the Alienfleet class which is used to create and manage the alien fleet in the game.
7/26/2026
"""

import pygame
from alien import Alien
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    

class Alienfleet:
    """A class to manage the alien fleet."""

    def __init__(self, game: 'AlienInvasion'):
        """Initialize the alien fleet."""
        self.game = game
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()  # Group to hold all alien sprites
        self.fleet_direction = self.settings.fleet_direction  
        self.fleet_drop_speed = self.settings.fleet_drop_speed

        self.create_fleet()  # Create the initial fleet of aliens
        

    def create_fleet(self):
        """Create a full fleet of aliens."""
        alien_h = self.settings.alien_h
        alien_w = self.settings.alien_w
        screen_h = self.settings.screen_h
        screen_w = self.settings.screen_w
        
        horizontal_spacing = self.settings.fleet_horizontal_spacing
        vertical_spacing = self.settings.fleet_vertical_spacing
        
        right_margin = self.settings.right_margin

        fleet_h, fleet_w = self.calculate_fleet_size(alien_h, screen_h, alien_w, screen_w)
                    
        
        y_offset, x_offset = self.calculate_offsets(alien_h, alien_w, screen_h, screen_w, horizontal_spacing, vertical_spacing, right_margin, fleet_h, fleet_w)  

        self._create_rectangle_fleet(alien_h, alien_w, horizontal_spacing, vertical_spacing, fleet_h, fleet_w, y_offset, x_offset)

    def _create_rectangle_fleet(self, alien_h, alien_w, horizontal_spacing,
        vertical_spacing, fleet_h, fleet_w, y_offset, x_offset):
        """Create a rectangular fleet of aliens."""
        for col in range(fleet_w):
            for row in range(fleet_h):
                current_y = (y_offset + row * (alien_h + vertical_spacing))
                current_x = (x_offset + col *(alien_w + horizontal_spacing))  # Calculate the x position for each alien in the column                
                
                self._create_alien(current_x, current_y)

    def calculate_offsets(self, alien_h, alien_w, screen_h, screen_w, horizontal_spacing,
        vertical_spacing, right_margin, fleet_h, fleet_w):
        """Calculate the offsets to center the fleet on the screen."""
        fleet_vertical_space = (fleet_h * alien_h + (fleet_h -1) * vertical_spacing)  # Total vertical space occupied by the fleet
        fleet_horizontal_space = (fleet_w * alien_w + (fleet_w - 1) * horizontal_spacing)
        y_offset = int((screen_h - fleet_vertical_space) // 2)  # Center the fleet vertically
        x_offset = int(screen_w - fleet_horizontal_space - right_margin)  # Center the fleet horizontally near the right edge
        
        # Start from the right side of the screen
        current_x = self.settings.screen_w - self.settings.alien_w - 40
        return y_offset,x_offset

           
    def calculate_fleet_size(self, alien_h, screen_h, alien_w, screen_w):
        """Calculate the number of rows and columns of aliens that can fit on the screen."""
        
        horizontal_spacing = self.settings.fleet_horizontal_spacing
        vertical_spacing = self.settings.fleet_vertical_spacing

        
        available_width = int(
            screen_w
            * self.settings.fleet_screen_fraction )

        available_width -= self.settings.right_margin

        available_height = (
            screen_h
            - self.settings.fleet_top_margin
            - self.settings.fleet_bottom_margin)

        fleet_columns = (
            available_width + horizontal_spacing
        ) // (
            alien_w + horizontal_spacing)

        fleet_rows = (
            available_height + vertical_spacing
        ) // (
            alien_h + vertical_spacing)

        return (
            max(1, fleet_rows),
            max(1, fleet_columns)
        )
        

    def _create_alien(self, current_x:int, current_y:int):
        """Create an alien and place it in the fleet."""
        new_alien = Alien(self, current_x, current_y)

        self.fleet.add(new_alien)  # Add the new alien to the fleet group
        
    def _check_fleet_edges(self):
        """Respond appropriately if any aliens have reached an edge."""
        alien: Alien
        for alien in self.fleet.sprites():

            reached_bottom = (
                self.fleet_direction > 0
                and alien.rect.bottom >= self.game.screen.get_rect().bottom
            )

            reached_top = (
                self.fleet_direction < 0
                and alien.rect.top <= self.game.screen.get_rect().top
            )

            if reached_bottom or reached_top:
                self._drop_alien_fleet()
                self.fleet_direction *= -1
                break

    def _drop_alien_fleet(self):
        """Drop the entire alien fleet down by the fleet_drop_speed."""
        for alien in self.fleet.sprites():
            alien.x -= self.fleet_drop_speed
            alien.rect.x = round(alien.x)

    def update_fleet(self):
        """Update the position of the alien fleet and check for edge collisions."""
        self._check_fleet_edges()
        self.fleet.update()  # Update the position of all aliens in the fleet

    
    def draw(self):
        """Draw all aliens in the fleet."""
        alien:'Alien'
        for alien in self.fleet:
            alien.draw_alien()  # Call the draw method for each alien
            
    def check_collisions(self, other_group):
        """Check for collisions between the alien fleet and another group (e.g., bullets)."""
        return pygame.sprite.groupcollide(self.fleet, other_group, True, True)
    
    def check_fleet_left(self):
        """Check if any alien in the fleet has reached the left edge of the screen."""
        alien: Alien
        for alien in self.fleet:
            if alien.rect.left <= 0:
                return True
        return False
    
    
    def check_destroyed_status(self):
        """Check if the alien fleet has been destroyed."""
        return not self.fleet
