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
        self.stick_length = 60
        self.stick_width = 10
        self.rotation = 0  # Angle in degrees
        self.rotation_speed = 120  # Degrees per second
        
        # Movement
        self.velocity_x = 100  # Pixels per second
        self.velocity_y = 0
        
        # State
        self.rotating_clockwise = False
        self.rotating_counter_clockwise = False
        self.flash_red = False
        self.flash_timer = 0
        
        # Collision radius (for simple circular collision)
        self.collision_radius = self.stick_length // 2 + self.stick_width // 2
    
    def handle_event(self, event):
        """Handle player input"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                self.rotating_counter_clockwise = True
            elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                self.rotating_clockwise = True
            elif event.key == pygame.K_UP or event.key == pygame.K_w:
                self.velocity_y = -100
            elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                self.velocity_y = 100
                
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                self.rotating_counter_clockwise = False
            elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                self.rotating_clockwise = False
            elif event.key == pygame.K_UP or event.key == pygame.K_w:
                if self.velocity_y < 0:
                    self.velocity_y = 0
            elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                if self.velocity_y > 0:
                    self.velocity_y = 0
    
    def update(self, dt):
        """Update player state"""
        # Update rotation
        if self.rotating_clockwise:
            self.rotation += self.rotation_speed * dt
        if self.rotating_counter_clockwise:
            self.rotation -= self.rotation_speed * dt
        
        # Keep rotation in 0-360 range
        self.rotation = self.rotation % 360
        
        # Update position
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt
        
        # Update flash timer
        if self.flash_red:
            self.flash_timer += dt
            if self.flash_timer > 0.2:  # Flash for 0.2 seconds
                self.flash_red = False
                self.flash_timer = 0
    
    def render(self, screen):
        """Render the player stick"""
        # Calculate stick endpoints
        angle_rad = math.radians(self.rotation)
        half_length = self.stick_length / 2
        
        end1_x = self.x + half_length * math.cos(angle_rad)
        end1_y = self.y + half_length * math.sin(angle_rad)
        end2_x = self.x - half_length * math.cos(angle_rad)
        end2_y = self.y - half_length * math.sin(angle_rad)
        
        # Choose color (red if flashing, otherwise white)
        color = (255, 100, 100) if self.flash_red else (255, 255, 255)
        
        # Draw the stick
        pygame.draw.line(screen, color, (end1_x, end1_y), (end2_x, end2_y), self.stick_width)
        
        # Draw center dot
        pygame.draw.circle(screen, (255, 200, 0), (int(self.x), int(self.y)), 5)
    
    def get_stick_endpoints(self):
        """Get the two endpoints of the stick"""
        angle_rad = math.radians(self.rotation)
        half_length = self.stick_length / 2
        
        end1 = (
            self.x + half_length * math.cos(angle_rad),
            self.y + half_length * math.sin(angle_rad)
        )
        end2 = (
            self.x - half_length * math.cos(angle_rad),
            self.y - half_length * math.sin(angle_rad)
        )
        
        return end1, end2
    
    def reset(self):
        """Reset player to starting position"""
        self.x = self.start_x
        self.y = self.start_y
        self.rotation = 0
        self.velocity_y = 0
        self.flash_red = False
        self.flash_timer = 0