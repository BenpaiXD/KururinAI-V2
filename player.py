import pygame
import math

class Player:
    """Player with a rotating stick that moves through the level"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.start_x = x
        self.start_y = y
        
        # Stick properties
        self.rectWidth = 10
        self.rectHeight = 100
        self.rectX = self.x - self.rectWidth / 2
        self.rectY = self.y - self.rectHeight / 2
        self.angle = 0
        self.rectColor = (201, 190, 255)
        self.circColor = (255, 219, 253)
        
        # Movement
        self.speed = 10         # pixels per frame
        self.rotationSpeed = 1  # degrees per frame
        self.velocity_x = 0
        self.velocity_y = 0
        
        # State
        self.rotating_clockwise = False
        self.rotating_counter_clockwise = False
        self.flash_red = False
        self.flash_timer = 0

    
    def handle_event(self, event):
        """Handle player input"""
        pass
    
    def handle_movement(self, keys):
        """Handle continuous movement (hold keys)"""
        move_x = 0
        move_y = 0
        
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            move_y = -1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            move_y = 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            move_x = -1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            move_x = 1
        
        # Normalize diagonal movement
        if move_x != 0 and move_y != 0:
            move_x *= 0.7071
            move_y *= 0.7071
        
        self.velocity_x = move_x * self.speed
        self.velocity_y = move_y * self.speed
    
    def update(self, dt):
        """Update player state"""
        
        # Update position
        self.x += self.velocity_x
        self.y += self.velocity_y
        
        # update rotation
        self.angle += self.rotationSpeed
                
        # Update flash timer
        if self.flash_red:
            self.flash_timer += dt
            if self.flash_timer > 0.2:  # Flash for 0.2 seconds
                self.flash_red = False
                self.flash_timer = 0
    
    
    def render(self, screen, camera=None):
        """Render the player stick"""
        
        # Choose color (red if flashing, otherwise white)
        color = (255, 100, 100) if self.flash_red else self.rectColor
        
        # Draw the stick
        surface = pygame.Surface((self.rectWidth, self.rectHeight), pygame.SRCALPHA)
        surface.fill(color)

        rotatedSurface = pygame.transform.rotate(surface, self.angle)
        rect = rotatedSurface.get_rect()
        rect.center = (self.x, self.y)
        
        
        screen.blit(rotatedSurface, rect)
        
        # Draw center dot
        pygame.draw.circle(screen, (255, 200, 0), (int(self.x), int(self.y)), 5)
    

    def reset(self):
        """Reset player to starting position"""
        self.x = self.start_x
        self.y = self.start_y
        self.angle = 0
        self.velocity_y = 0
        self.flash_red = False
        self.flash_timer = 0