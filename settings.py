"""
Updated version of Alien Invasion
Gama MATHURIN
Alien invasion game consist of a multi level game where a ship have to destroy an alien fleet. 
The tutorial file and repo have been update in order to change the mechanics of the game. 
Main file to contain the Settings class which is used to store all settings for Alien Invasion.
7/26/2026
"""
import pathlib

class Settings:
    """A class to store all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's settings."""
        self.name: str = "Alien Invasion"
        # Screen settings
        self.screen_w = 1200
        self.screen_h = 700 # Updated the height of the screen to fit horizontally
        self.FPS = 60
        self.bg_file = pathlib.Path.cwd() / 'Assets' / 'images' / 'Starbasesnow.png'
        self.difficulty_scale = 1.1
        self.scores_file = pathlib.Path.cwd() / 'Assets' / 'file' / 'scores.json'

        self.ship_file = pathlib.Path.cwd() / 'Assets' / 'images' / 'ship2(no bg).png' 
        self.ship_w = 40
        self.ship_h = 60
        self.ship_speed = 5
        self.starting_ship_count = 3
       
        self.bullet_file = pathlib.Path.cwd() / 'Assets' / 'images' / 'laserBlast.png'
        self.laser_sound = pathlib.Path.cwd() / 'Assets' / 'sound' / 'laser.mp3'
        self.impact_sound = pathlib.Path.cwd() / 'Assets' / 'sound' / 'impactSound.mp3'
        
        self.alien_file = pathlib.Path.cwd() / 'Assets' / 'images' / 'enemy_4.png'
        self.alien_w = 40
        self.alien_h = 40
        self.fleet_speed = 2        
        self.fleet_direction = 1  # 1 represents down; -1 represents up 
        self.fleet_drop_speed = 40 # How quickly the fleet drops down when it hits the top or bottom edge
        #alien fleet settings
        self.fleet_horizontal_spacing = 25  # Horizontal spacing between aliens in the fleet
        self.fleet_vertical_spacing = 25   # Vertical spacing between aliens in the fleet
        
        self.fleet_top_margin = 50  # Margin from the top edge of the screen for the alien fleet
        self.fleet_bottom_margin = 50  # Margin from the bottom edge of the screen for the alien fleet
        self.right_margin = 40  # Margin from the right edge of the screen for the alien fleet
        
        self.fleet_screen_fraction = 0.50
        
        self.button_w = 200
        self.button_h = 50 
        self.button_color = (0,135,50)

        self.text_color = (255,255,255)
        self.button_font_size = 48
        self.HUD_font_size = 20 
        self.font_file = pathlib.Path.cwd() / 'Assets'/ 'Fonts' / 'Silkscreen' / 'Silkscreen-Bold.ttf'
                
    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game."""
        self.ship_speed = 5
        self.starting_ship_count = 3
        
        self.bullet_w = 60
        self.bullet_h = 10
        self.bullet_speed = 7
        self.bullet_amount = 5
        
        self.fleet_speed = 2
        self.fleet_drop_speed = 40# How quickly the fleet drops down when it hits the top or bottom edge
        self.alien_points = 50
        
    def increase_difficulty(self):
        """Increase speed settings and alien point values."""
        self.ship_speed *= self.difficulty_scale
        self.bullet_speed *= self.difficulty_scale
        self.fleet_speed *= self.difficulty_scale
        