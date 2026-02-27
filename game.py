import pygame
from player import Player
from level import Level

class Game:
    """Main game class that manages game state and coordinates between components"""
    
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Game state
        self.state = "playing"  # playing, game_over, victory
        self.collision_count = 0
        self.max_collisions = 3  # Game over after 3 hits
        
        # Create level
        self.level = Level(screen_width, screen_height)
        
        # Create player
        start_x = 100
        start_y = screen_height // 2
        self.player = Player(start_x, start_y)
        
        # Font for UI
        self.font = pygame.font.Font(None, 36)
        
    def handle_event(self, event):
        """Handle input events"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                self.reset()
        
        # Pass events to player for input handling
        if self.state == "playing":
            self.player.handle_event(event)
            self.player.handle_movement(pygame.key.get_pressed())
    
    def update(self, dt):
        """Update game state"""
        if self.state == "playing":
            # Update player
            self.player.update(dt)
            
            # Check collisions
            if self.level.check_collision(self.player):
                self.collision_count += 1
                if self.collision_count >= self.max_collisions:
                    self.state = "game_over"
                else:
                    # Small feedback on collision
                    self.player.flash_red = True
            
            # Check if reached goal
            if self.level.check_goal(self.player):
                self.state = "victory"
    
    def render(self, screen):
        """Render all game objects"""
        # Draw level
        self.level.render(screen)
        
        # Draw player
        self.player.render(screen)
        
        # Draw UI
        self.render_ui(screen)
    
    def render_ui(self, screen):
        """Render UI elements"""
        # Collision counter
        health_text = f"Hits: {self.collision_count}/{self.max_collisions}"
        text_surface = self.font.render(health_text, True, (255, 255, 255))
        screen.blit(text_surface, (10, 10))
        
        # Game state messages
        if self.state == "game_over":
            self.show_message(screen, "GAME OVER - Press R to Restart", (255, 50, 50))
        elif self.state == "victory":
            self.show_message(screen, "VICTORY! - Press R to Restart", (50, 255, 50))
    
    def show_message(self, screen, message, color):
        """Show centered message on screen"""
        text_surface = self.font.render(message, True, color)
        text_rect = text_surface.get_rect(center=(self.screen_width // 2, self.screen_height // 2))
        screen.blit(text_surface, text_rect)
    
    def reset(self):
        """Reset the game"""
        self.state = "playing"
        self.collision_count = 0
        self.player.reset()