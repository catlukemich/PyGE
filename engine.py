from VDebugger.vdebugger import *

import pygame
import pygame_gui
import pygame_gui.windows.ui_confirmation_dialog
import globs
import elements
import ui.ui
import tools

class Engine(elements.Collection):

    def __init__(self):
        ''' Initialize instance variables '''
        self.elements : list[elements.Element] = []
        self.clock = pygame.time.Clock()
        self.quit_dialog = None

        # self.clock = pygame.time.Clock()
        ''' Start the engine the whole game loop'''
        self.init()  # <-- Initialization.
        self.loop()  # <-- Actual game loop.
        self.quit()  # <-- Quit after done (without confirmation; cleanup).


    def init(self):
        # Initialize pygame
        pygame.init()

        # Display creation:
        globs.Globals.screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
        pygame.display.set_caption("PyGE")

        # Create subelements
        globs.Globals.gui = ui.ui.UI()
        globs.Globals.tooling = tools.Tools()

        # Assign subelements
        self.addAll(globs.Globals.tooling, globs.Globals.gui)



    def loop(self):
        ''' Main application loop '''
        looping = True
        while looping:
            seconds = self.clock.tick(30) / 1000.0
            ## Event handling, update and drawing:
            for event in pygame.event.get():
                looping = self.handle(event)
                if event.type == pygame_gui.UI_CONFIRMATION_DIALOG_CONFIRMED:
                    looping = False
                    break  # <-- Break out, out of event loop for the "looping" variable (^^^ look above) to not get overriden by further iterations .
            self.update(seconds)
            self.draw()
            
            ## Final, pygame update:
            pygame.display.update()
            


    def handle(self, event = None) -> bool:
        if event.type == pygame.QUIT:
            return self.handleUserQuit()
            # return False      
        result = True
        for element in self.elements:
            result = element.handle(event)
        if result == True: return result  # <-- True. Always true.
        return True

    def handleUserQuit(self):# <-- Handle user requested quit
            gui : ui.ui.UI = globs.Globals.gui
            self.quit_dialog = pygame_gui.windows.ui_confirmation_dialog.UIConfirmationDialog(
                (10, 10, 100, 100), 
                window_title="Quit",
                action_long_desc= "Are you sure you want to quit Pygame Game Engine?",
                blocking=True
            )
            self.quit_dialog.show()
            return True

    def update(self, seconds):
        # Update: 
        for element in self.elements:
            element.update(seconds)


    def draw(self):
        # Drawing: 
        globs.Globals.screen.fill("white")
        for element in self.elements:
            element.draw()


    def quit(self):
        # Quit after the loop has finished:
        pygame.quit()

if __name__ == "__main__":
    engine = Engine()