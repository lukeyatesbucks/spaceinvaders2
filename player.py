import pygame

class Player:
    def __init__(self, x, y, speed, game_width):
        self.x = x
        self.y = y
        self.speed = speed
        self.game_width = game_width
        self.width = 13
        self.height = 8

        # Define the player sprite using packed binary integers
        self.sprite = (
            0b0000001000000,
            0b0000011100000,
            0b0000011100000,
            0b0111111111110,
            0b1111111111111,
            0b1111111111111,
            0b1111111111111,
            0b1111000001111
        )

    def update(self, keys):
        """Handle player movement based on pressed keys."""
        if keys[pygame.K_LEFT] and self.x > 5:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < self.game_width - self.width - 5:
            self.x += self.speed

    # shooty code goes here
    
    def draw(self, surface):
        """Render the packed bitmask sprite onto the canvas bit by bit."""
        for row_index, row_val in enumerate(self.sprite):
            for col_index in range(self.width):
                if row_val & (1 << (self.width - 1 - col_index)):
                    draw_x = self.x + col_index
                    draw_y = self.y + row_index
                    surface.set_at((int(draw_x), int(draw_y)), (0, 255, 0))