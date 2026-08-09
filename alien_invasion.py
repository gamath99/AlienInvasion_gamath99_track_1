"""
Updated version of Alien Invasion
Gama MATHURIN
Alien invasion game consist of a multi level game where a ship have to destroy an alien fleet. 
The tutorial file and repo have been update in order to change the mechanics of the game. 
Main file to run the game and manage the game assets and behavior.
7/26/2026
"""
import sys
import pygame
from settings import Settings
from game_stats import GameStats
from ship import Ship
from arsenal import Arsenal
from alien import Alien
from alien_fleet import Alienfleet
from time import sleep
from button import Button
from hud import HUD

class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()

        self.screen = pygame.display.set_mode((self.settings.screen_w, self.settings.screen_h))
        pygame.display.set_caption(self.settings.name)

        self.screen = pygame.display.set_mode((1200, 700)) # updated the screen display to fit the game horizontally 
        pygame.display.set_caption("Alien Invasion")
        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(self.bg, (self.settings.screen_w, self.settings.screen_h))

        self.game_stats = GameStats(self)
        self.hud = HUD(self)  # Create an instance of the HUD class
        self.running = True

        self.clock = pygame.time.Clock()
        
        pygame.mixer.init()  # Initialize the mixer module for sound
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)  # Load the laser sound
        self.laser_sound.set_volume(0.7)  # Set the volume for the laser sound
        
        self.impact_sound = pygame.mixer.Sound(self.settings.impact_sound)  # Load the impact sound
        self.impact_sound.set_volume(0.7)  # Set the volume for the impact sound


        self.ship = Ship(self, Arsenal(self))
        self.alien_fleet =Alienfleet(self)  # Create an instance of the Alienfleet class
        self.alien_fleet.create_fleet()  # Create the initial fleet of aliens
                
        self.play_button = Button(self, 'Play')
        self.game_active = False # Flag to track if the game is active or paused
        
    def run_game(self):
        """Start the main loop for the game."""
        #Game loop to run the game until the user quits
        while self.running:
            # Watch for keyboard and mouse events.
            self._check_events()
            
            if self.game_active:
                self.ship.update()
                self.alien_fleet.update_fleet()  # Update the fleet of aliens
                self._check_collisions()
            # Make the most recently drawn screen visible.
            self._update_screen()
            self.clock.tick(self.settings.FPS) 
            
    def _check_collisions(self):
        #check collision for ship 
        if self.ship.check_collisions(self.alien_fleet.fleet):
            self._check_game_status()  # Check the game status to reset the level or end the game 
            # the ship to recenter
            # subtract one life if possible 
            
     #check collisions for alien and bottom of screen
        if self.alien_fleet.check_fleet_left():
            self._check_game_status()

        #check collisions of projectiles and aliens 
        collisions = self.alien_fleet.check_collisions(self.ship.arsenal.arsenal)
        if collisions:
            self.impact_sound.play()    
            self.impact_sound.fadeout(500)
            self.game_stats.update(collisions)
            self.hud.update_scores()  # Update the HUD scores after collisions
            
        if self.alien_fleet.check_destroyed_status():
            self._reset_level()
            self.settings.increase_difficulty()
            # Update game stats level
            self.game_stats.update_level()
            # Update HUD view 
            self.hud._update_level()
            
    def _check_game_status(self):
        """Check the game status and handle game over or level reset."""
        if self.game_stats.ships_left > 0:
            self.game_stats.ships_left -= 1
            self._reset_level()
            sleep(0.5)
        else:
            self.game_active = False


        
       
        
    
    def _reset_level(self):
        """Reset the level by clearing the arsenal and alien fleet, and creating a new fleet."""
        self.ship.arsenal.arsenal.empty()
        self.alien_fleet.fleet.empty()
        self.alien_fleet.create_fleet()
        
    def restart_game(self):
        """Restart the game by resetting settings, stats, and creating a new fleet."""
        self.settings.initialize_dynamic_settings()        
        self.game_stats.reset_stats()
        
        self.hud.update_scores()
        self._reset_level()
        self.ship._center_ship()
        self.game_active = True
        pygame.mouse.set_visible (False)

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.blit(self.bg, (0, 0))
        self.ship.draw()
        self.alien_fleet.draw()  #Draw all the alien in the fleet to the screen
        self.hud.draw()  # Draw the HUD elements (score, max score, hi score)
        
        if not self.game_active:
            self.play_button.draw()
            pygame.mouse.set_visible(True)
            
        pygame.display.flip()

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                self.game_stats.save_scores()  # Save scores before quitting
                pygame.quit()
                sys.exit() # Limit the frame rate to 60 FPS
            elif event.type == pygame.KEYDOWN and self.game_active == True:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_button_clicked()
                
    def _check_button_clicked(self):
        """Check if the play button is clicked and restart the game if so."""
        mouse_pos = pygame.mouse.get_pos()
        if self.play_button.check_clicked(mouse_pos):
            self.restart_game()

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        pass
        """Respond to key releases."""
        if event.key == pygame.K_UP:
            self.ship.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = False
       
    
    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_UP:
            self.ship.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = True
        elif event.key == pygame.K_SPACE:
            if self.ship.fire():
                # play the laser sound
                self.laser_sound.play()    
                self.laser_sound.fadeout(250)  # Fade out the sound after 250 milliseconds
        elif event.key == pygame.K_q:
            self.running = False
            self.game_stats.save_scores()  # Save scores before quitting
            pygame.quit()
            sys.exit() # Limit the frame rate to 60 FPS

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
