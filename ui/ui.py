import pygame
from pygame.event import Event
import pygame_gui

import globs
import elements


class UI(elements.Collection):

    def __init__(self) -> None:
        super().__init__()
        
        ## Composition of UIManager:
        size = pygame.display.get_window_size()
        self.manager = pygame_gui.UIManager(size)   # <-- The uimanager encapsulated by the UI.

    def add(self, element : elements.Element):
        self.elements.append(element)

    def remove(self, element : elements.Element):
        self.elements.remove(element)

    def handle(self, event: Event) -> bool:
        super().handle(event)
        self.manager.process_events(event)
        return True

    def draw(self):
        super().draw()
        self.manager.draw_ui(globs.Globals.screen)
    
    def update(self, seconds: float):
        super().update(seconds)
        self.manager.update(seconds)