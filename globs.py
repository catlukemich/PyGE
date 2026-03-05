# Global variables holding module


class Globals:
    import pygame
    import tools
    import ui.ui

    screen : pygame.Surface  # <-- The available screen for drawing.
    gui : ui.ui.UI  # <-- The graphical user interface framework.
    tooling : tools.Tools  # <-- The tools panel.

