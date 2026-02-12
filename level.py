import pygame
import math

class Wall:
    """Represents a wall obstacle in the level"""
    
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = (100, 100, 150)
    
    def render(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
    
    def check_line_collision(self, p1, p2):
        """Check if a line segment intersects with this wall"""
        # Simple AABB line intersection
        # Get line bounds
        min_x = min(p1[0], p2[0])
        max_x = max(p1[0], p2[0])
        min_y = min(p1[1], p2[1])
        max_y = max(p1[1], p2[1])
        
        # Check if line bounding box intersects wall
        if (max_x < self.rect.left or min_x > self.rect.right or
            max_y < self.rect.top or min_y > self.rect.bottom):
            return False
        
        # More precise check: test line against all four edges
        return self._line_rect_intersect(p1, p2)
    
    def _line_rect_intersect(self, p1, p2):
        """Check if line intersects rectangle"""
        x1, y1 = p1
        x2, y2 = p2
        
        # Check all four edges of rectangle
        edges = [
            ((self.rect.left, self.rect.top), (self.rect.right, self.rect.top)),
            ((self.rect.right, self.rect.top), (self.rect.right, self.rect.bottom)),
            ((self.rect.right, self.rect.bottom), (self.rect.left, self.rect.bottom)),
            ((self.rect.left, self.rect.bottom), (self.rect.left, self.rect.top))
        ]
        
        for edge_p1, edge_p2 in edges:
            if self._line_segments_intersect(p1, p2, edge_p1, edge_p2):
                return True
        
        # Also check if player center is inside wall
        if self.rect.collidepoint(p1):
            return True
            
        return False
    
    def _line_segments_intersect(self, p1, p2, p3, p4):
        """Check if two line segments intersect"""
        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4
        
        denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        if abs(denom) < 1e-10:
            return False
        
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / denom
        u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / denom
        
        return 0 <= t <= 1 and 0 <= u <= 1


class Goal:
    """Goal area that the player must reach"""
    
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = (50, 255, 50)
    
    def render(self, screen):
        pygame.draw.rect(screen, self.color, self.rect, 3)  # Draw outline
        # Draw semi-transparent fill
        s = pygame.Surface((self.rect.width, self.rect.height))
        s.set_alpha(50)
        s.fill(self.color)
        screen.blit(s, (self.rect.x, self.rect.y))
    
    def check_reached(self, player_x, player_y):
        """Check if player has reached the goal"""
        return self.rect.collidepoint(player_x, player_y)


class Level:
    """Manages the level layout with walls and goal"""
    
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.walls = []
        self.goal = None
        
        # Create a simple test level
        self.create_test_level()
    
    def create_test_level(self):
        """Create a simple test level layout"""
        # Top and bottom boundaries
        self.walls.append(Wall(0, 0, self.screen_width, 50))
        self.walls.append(Wall(0, self.screen_height - 50, self.screen_width, 50))
        
        # Create a simple maze
        # Horizontal walls with gaps
        self.walls.append(Wall(200, 150, 200, 30))
        self.walls.append(Wall(200, 400, 200, 30))
        
        # Vertical walls
        self.walls.append(Wall(450, 200, 30, 150))
        
        # More obstacles
        self.walls.append(Wall(550, 150, 30, 200))
        
        # Goal at the end
        self.goal = Goal(self.screen_width - 100, self.screen_height // 2 - 40, 60, 80)
    
    def render(self, screen):
        """Render all level elements"""
        for wall in self.walls:
            wall.render(screen)
        
        if self.goal:
            self.goal.render(screen)
    
    def check_collision(self, player):
        """Check if player's stick collides with any walls"""
        end1, end2 = player.get_stick_endpoints()
        
        # Check collision with each wall
        for wall in self.walls:
            if wall.check_line_collision(end1, end2):
                return True
            if wall.check_line_collision((player.x, player.y), end1):
                return True
            if wall.check_line_collision((player.x, player.y), end2):
                return True
        
        return False
    
    def check_goal(self, player):
        """Check if player has reached the goal"""
        if self.goal:
            return self.goal.check_reached(player.x, player.y)
        return False