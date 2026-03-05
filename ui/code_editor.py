import pygame
import pygame_texteditor
import elements
import globs


class CodeEditor(elements.Element, pygame_texteditor.TextEditor):
    ''' Wrapper class around pygame-texteditor'''

    def __init__(self) -> None:
        pygame_texteditor.TextEditor.__init__(self,
            offset_x=200, offset_y=0, editor_width=600, editor_height=600, screen=pygame.display.get_surface()
        )
        self.set_line_numbers(True)
        self.set_syntax_highlighting(True)
        self.set_font_size(18)

    def run(self):
        # minimal pygame setup

        pygame.display.set_caption("PyGE - Code editor")
        pygame.display.get_surface().fill((200, 200, 200))  # background coloring

        # TextEditor in the pygame-loop
        looping = True
        while looping:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    looping = False
            # INPUT - Mouse + Keyboard
            pygame_events = events
            pressed_keys = pygame.key.get_pressed()
            mouse_x, mouse_y = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            # displays editor functionality once per loop
            self.display_editor(pygame_events, pressed_keys, mouse_x, mouse_y, mouse_pressed)
            pygame.display.update()  # updates pygame window
            
        pygame.display.set_caption("PyGE")
    
    def display_editor(self, pygame_events, pressed_keys, mouse_x, mouse_y, mouse_pressed):
        """Display the editor.

        The function should be called once within every pygame loop.

        :param pygame_events:
        :param pressed_keys:
        :param mouse_x:
        :param mouse_y:
        :param mouse_pressed:
        """
        # needs to be called within a while loop to be able to catch key/mouse input and update visuals throughout use.
        self.cycleCounter = self.cycleCounter + 1
        # first iteration
        if self.first_iteration_boolean:
            # paint entire area to avoid pixel error beneath line numbers
            pygame.draw.rect(
                self.screen,
                self.color_coding_background,
                (
                    self.editor_offset_x,
                    self.editor_offset_y,
                    self.editor_width,
                    self.editor_height,
                ),
            )
            self.first_iteration_boolean = False

        self.handle_keyboard_input(pygame_events, pressed_keys)
        self.handle_mouse_input(pygame_events, mouse_x, mouse_y, mouse_pressed)

        self.update_line_number_display()

        # RENDERING 1 - Background objects
        self.render_background_coloring()
        self.render_line_numbers()

        # RENDERING 2 - Line contents, caret
        self.render_highlight(mouse_x, mouse_y)
        if self.syntax_highlighting_python:
            # syntax highlighting for code
            line_contents = self.get_syntax_coloring_dicts()
        else:
            # single-color text
            line_contents = self.get_single_color_dicts()
        self.render_line_contents(line_contents)
        self.render_caret()

        # RENDERING 3 - scrollbar
        self.render_scrollbar_vertical()
        self.clock.tick(self.FPS)

    