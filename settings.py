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

        self.ship_file = pathlib.Path.cwd() / 'Assets' / 'images' / 'ship2(no bg).png' 
        self.ship_w = 40
        self.ship_h = 60
        self.ship_speed = 5

        self.bullet_file = pathlib.Path.cwd() / 'Assets' / 'images' / 'laserBlast.png'
        self.laser_sound = pathlib.Path.cwd() / 'Assets' / 'sound' / 'laser.mp3'
        self.bullet_speed = 7
        self.bullet_w = 60
        self.bullet_h = 10
        self.bullet_amount = 5