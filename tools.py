import pygame
from VDebugger.vdebugger import vd
import elements
import ui.button
import ui.code_editor
import pygame_gui
import globs 

 

class Tools(elements.Element):

    def __init__(self) -> None:
        button_width = 200 # Button width
        button_height = 24
        top_margin = 10
        v_offset = 30 # Vertical offset

        self.new_sprite = pygame_gui.elements.UIButton(
            (10, 10, button_width, button_height), text="New Sprite")
        self.edit_sprite = pygame_gui.elements.UIButton(
            (10, 10 + v_offset * 1 , button_width, button_height), text="Edit Sprite")
        self.delete_sprite = pygame_gui.elements.UIButton(
            (10, 10 + v_offset * 2 , button_width, button_height), text="Delete Sprite")
        self.code_editor = pygame_gui.elements.UIButton(
            (10, 10 + v_offset * 3 , button_width, button_height), text="Code Editor")

        pass


    def displayCodeEditor(self):
        self.code_editor_view = ui.code_editor.CodeEditor()
        self.code_editor_view.run()
        pygame.init()
        pygame.display.set_mode((800, 600))


    def draw(self):
        ''' Draw the tools on the left side of the screen inside the panel '''
        w, h = globs.Globals.screen.get_size()
        pygame.draw.rect(globs.Globals.screen, (200,200,200), ( 0, 0, 220, h))

    def handle(self, event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.new_sprite:
                vd("click", "uup")
            if event.ui_element == self.code_editor:
                self.displayCodeEditor()

        return True