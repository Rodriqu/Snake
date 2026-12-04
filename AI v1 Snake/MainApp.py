from Snake import Snake
import pygame as pg
import sys
from time import perf_counter
import random
import preferences

class MainApp:
    
    def __init__(self, gap=3, width=1080, height=720, rect=15, delay=preferences.delay):
        self.__gap = gap
        self.__size = width + self.__gap, height + self.__gap
        self.__rect = pg.Rect(self.__gap, 0, rect, rect)

        self.__delay = delay

        self.__screen = pg.display.set_mode(self.__size)

        self.pos_arr = []
        self.__initalizeArr()

        self.snake = Snake()
        self._initializeSnake()

        self.__food_eaten = False
        self._randFood()

        self.t1 = perf_counter()

    def __initalizeArr(self):
        self.pos_arr = []
        for i in range(int(self.__size[0]/(self.__rect.width + self.__gap))):
            self.pos_arr.append([])
            for j in range(int(self.__size[1]/(self.__rect.height + self.__gap))):
                self.pos_arr[i].append(0)

    def _initializeSnake(self):
        self.snake = Snake()
        self.snake = Snake([len(self.pos_arr)/2, len(self.pos_arr[0])/2])
        self.pos_arr[int(len(self.pos_arr)/2)][int(len(self.pos_arr[0])/2)] = 1
        self._placeSnake(len(self.pos_arr)/2, len(self.pos_arr[0])/2 + 1)
        self._placeSnake(len(self.pos_arr)/2, len(self.pos_arr[0])/2 + 2)


    def _placeSnake(self, x, y):
        self.pos_arr[int(x)][int(y)] = 1
        self.snake.insert([int(x), int(y)])

    def moveSnake(self):
        self.__food_eaten = False
        pos = self.snake.head.data
        d = self.snake.direction

        x = 0
        y = 0
        
        if d is 'N':
            y = -1
        elif d is 'S':
            y = 1
        elif d is 'W':
            x = -1
        else:
            x = 1

        if int(pos[0]) + x >= len(self.pos_arr) or (int(pos[0]) + x < 0) or int(pos[1]) + y >= len(self.pos_arr[0]) or int(pos[1]) + y < 0:
            self.reset()
            return
            
        arr = self.pos_arr[int(pos[0]) + x][int(pos[1]) + y]
        if arr is - 1:
            self.snake.insert_on_head()
            self.__food_eaten = True
            self._randFood()
        elif arr is 1:
            self.reset()
            return
        else:
            pos_tail = self.snake.tail.data
            self.pos_arr[int(pos_tail[0])][int(pos_tail[1])] = 0
            self.snake.place_tail_on_head()
            
        pos[0] += x
        pos[1] += y
        self.pos_arr[int(pos[0])][int(pos[1])] = 1


    def setSnakeDirection(self, direction):
        self.snake.direction = direction

    def _randFood(self):
        random.seed()
        x = random.randint(0, len(self.pos_arr) - 1)
        y = random.randint(0, len(self.pos_arr[0]) - 1)
        if self.pos_arr[x][y] is 0:
            self.pos_arr[x][y] = -1
        else:
            self._randFood()

    def GetFoodEaten(self):
        return self.__food_eaten
            
        
    def _input(self):
        events = pg.event.get()
        for event in events:
            if event.type == pg.QUIT: sys.exit()
        return events

    def __draw(self):
        self.__screen.fill(pg.Color('black'))

        temp_rect = self.__rect
        for x in self.pos_arr:
            temp_rect.top = self.__gap
            for y in x:
                if y == 1:
                    self.__screen.fill(pg.Color('white'), temp_rect)
                elif y == -1:
                    self.__screen.fill(pg.Color('red'), temp_rect)
                temp_rect = temp_rect.move(0, self.__gap + self.__rect.height)
            temp_rect = temp_rect.move(self.__gap + self.__rect.width, 0)
            
        pg.display.flip()

    def _update(self):
        return
            

    def mainLoop(self):
        while True:
            if perf_counter() > self.t1 + self.__delay:
                self.moveSnake()
                self.t1 = perf_counter()
                
                self._input()
                self._update()
                self.__draw()

    def reset(self):
        self.__initalizeArr()
        self._initializeSnake()
        self._randFood()
        self.t1 = perf_counter()

if __name__ == "__main__":
    app = MainApp()
    app.mainLoop()
    

        

    
    
