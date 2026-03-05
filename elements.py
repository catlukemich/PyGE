import pygame


class Element():
    ''' Application element - that supports event handling, update and drawing '''

    def handle(self, event : pygame.event.Event) -> bool:
        """ Handle events by this application element and respond with a boolean value """
        return True # <-- By default return a positivie result.


    def update(self, seconds : float):
        """ Update this application element """
        pass


    def draw(self):
        """ Draw this application element """
        pass
        
class Collection(Element):
    ''' A collection of application elements '''

    def __init__(self, elements = []) -> None:
        self.elements : list[Element] = elements or []
        pass


    def add(self, element):
        """ Add application element to the collection of application elements """
        self.elements.append(element)

    def addAll(self, *elements):
        for element in elements:
            self.add(element)
    
    def remove(self, element):
        """ Remove application element from the collection of application elements """
        self.elements.remove(element)

    def removeAll(self, *elements):
        for element in elements:
            self.remove(element)


    def handle(self, event : pygame.event.Event) -> bool:
        """ Handle every element of the application elements """
        result = True
        for element in self.elements:
            result = element.handle(event)
        if result == True: return result  # <-- True.
        return False


    def update(self, seconds : float):
        for element in self.elements:
            element.update(seconds)
        pass


    def draw(self):
        for element in self.elements:
            element.draw()
        pass