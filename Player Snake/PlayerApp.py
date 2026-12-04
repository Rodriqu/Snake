from MainApp import MainApp
import pygame as pg
import sys

class PlayerApp(MainApp):

    def __init__(self):
        super().__init__()

        pg.display.set_caption("Player Snake")

    def _input(self):
        events = super()._input()
        for event in events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_LEFT:
                    self.__turn()
                elif event.key == pg.K_RIGHT:
                    self.__turn(False)


    def __turn(self, left=True):
        d = self.snake.direction
        
        if d is 'N':
            if left:
                d = 'W'
            else:
                d = 'E'
        elif d is 'S':
            if left:
                d = 'E'
            else:
                d = 'W'
        elif d is 'W':
            if left:
                d = 'S'
            else:
                d = 'N'
        else:
            if left:
                d = 'N'
            else:
                d = 'S'
                
        self.setSnakeDirection(d)
        

if __name__ == "__main__":
    app = PlayerApp()
    app.mainLoop()
