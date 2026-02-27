import pygame

class Camera:
    def __init__(self, world_width, world_height, screen_width, screen_height):
        self.offset = pygame.Vector2(0, 0)
        self.world_width = world_width
        self.world_height = world_height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.freecam = False
        self.freecam_speed = 400
        self.zoom = 1.0
        self.min_zoom = 0.25
        self.max_zoom = 3.0
        self.zoom_speed = 0.1

    def apply(self, rect):
        """Convert world-space rect to screen-space, accounting for zoom."""
        screen_cx = self.screen_width / 2
        screen_cy = self.screen_height / 2

        # Scale position relative to screen center
        x = (rect.x - self.offset.x) * self.zoom + screen_cx - (screen_cx * self.zoom)
        y = (rect.y - self.offset.y) * self.zoom + screen_cy - (screen_cy * self.zoom)
        w = rect.width * self.zoom
        h = rect.height * self.zoom

        return pygame.Rect(x, y, w, h)

    def apply_pos(self, pos):
        screen_cx = self.screen_width / 2
        screen_cy = self.screen_height / 2
        x = (pos[0] - self.offset.x) * self.zoom + screen_cx - (screen_cx * self.zoom)
        y = (pos[1] - self.offset.y) * self.zoom + screen_cy - (screen_cy * self.zoom)
        return (x, y)

    def apply_surface(self, surface):
        """Scale a surface by the current zoom level."""
        w = int(surface.get_width() * self.zoom)
        h = int(surface.get_height() * self.zoom)
        return pygame.transform.scale(surface, (w, h))

    def handle_zoom(self, event):
        """Call this inside your event loop."""
        if event.type == pygame.MOUSEWHEEL:
            self.zoom += event.y * self.zoom_speed
            self.zoom = max(self.min_zoom, min(self.zoom, self.max_zoom))

    def follow(self, target_rect):
        self.offset.x = target_rect.centerx - self.screen_width / 2
        self.offset.y = target_rect.centery - self.screen_height / 2

    def update(self, dt, keys, target_rect):
        if self.freecam:
            speed = self.freecam_speed / self.zoom  # feel consistent at any zoom
            if keys[pygame.K_LEFT]:  self.offset.x -= speed * dt
            if keys[pygame.K_RIGHT]: self.offset.x += speed * dt
            if keys[pygame.K_UP]:    self.offset.y -= speed * dt
            if keys[pygame.K_DOWN]:  self.offset.y += speed * dt
        else:
            self.follow(target_rect)