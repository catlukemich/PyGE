import pygame
import elements
import globs

class Button(elements.Element):
    
    def __init__(self, text, x = 0, y = 0, w = 0, h = 0, command = None) -> None:
        self.text = text
        self.position = pygame.math.Vector2(x, y)
        self.dimensions = pygame.math.Vector2(w, h)
        self.command = command
        pass

    
    def handle(self, event : pygame.event.Event) -> bool:
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            x, y = event.pos
            if x > self.position.x and x < self.position.x + self.dimensions.x \
              and y > self.position.y and y < self.position.y + self.dimensions.y:
                if self.command:
                    self.command()
                return True
        
        return False



    def draw(self):
        # Draw the white background:
        pygame.draw.rect(globs.Globals.screen, "white", 
            (self.position.x, self.position.y, self.dimensions.x, self.dimensions.y)
        )

        font = pygame.font.SysFont("Sans-Serif", 28)
        font = pygame.font.Font("resources/roboto.ttf", size=14)
        inprint = font.render(self.text, True, "black")
        globs.Globals.screen.blit(inprint, (self.position.x + 4, self.position.y + 2))

        pass

