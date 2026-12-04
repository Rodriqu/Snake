from MainApp import MainApp
import pygame as pg
import random


class AIApp(MainApp):

    def __init__(self, **kw):
        super().__init__(**kw)

        pg.display.set_caption("AI Snake v1")
            
        self.inputs = []
        for i in range(0, 1202):
            self.inputs.append(0)

        self.gen = [0,0]

        self.snakes = []
        self.__initializeSnakes()

        self.fit = 0
        self.fit_food = 0

        self.count = 0

    def __initializeSnakes(self):
        self.snakes = []
        for i in range(0, 50):
            self.snakes.append([0, 0, self.__randDNA()])

    def __emptyDNA(self):
        dna = []
        for i in range(0, 2404):
            dna.append(0)
        return dna

    def __randDNA(self):
        dna = self.__emptyDNA()
            
        random.seed()
        for index, item in enumerate(dna):
            dna[index] = random.randint(0, 1)
        return dna

    def __updateInputs(self):
        index = 0
        head_x = self.snake.head.get_data()[0]
        head_y = self.snake.head.get_data()[1]
        for x, it in enumerate(self.pos_arr):
            for y, item in enumerate(self.pos_arr[x]):
                if item is 1:
                    if head_y is y and head_x is x:
                        self.inputs[index + 400] = 1
                    else:
                        self.inputs[index + 400] = 0
                    
                    self.inputs[index] = 1
                    self.inputs[index + 800] = 0  
                elif item is -1:
                    self.inputs[index] = 0
                    self.inputs[index + 400] = 0
                    self.inputs[index + 800] = 1
                else:
                    self.inputs[index] = 0
                    self.inputs[index + 400] = 0
                    self.inputs[index + 800] = 0
                index += 1

        d = self.snake.direction
                
        if d is 'N':
            self.inputs[1200] = 1
            self.inputs[1201] = 0
        elif d is 'S':
            self.inputs[1200] = 0
            self.inputs[1201] = 0
        elif d is 'W':
            self.inputs[1200] = 0
            self.inputs[1201] = 1
        else:
            self.inputs[1200] = 1
            self.inputs[1201] = 1

    def __output(self):
        out = [0,0]
        index = 0
        for item in self.inputs:
            out[0] += item * self.snakes[self.gen[1]][2][index]
            out[1] += item * self.snakes[self.gen[1]][2][index + 1202]
            index += 1

        size = self.snake.size()
        mid = (size + 1)/2
        
        if out[0] > mid:
            out[0] = 1
        else:
            out[0] = 0

        if out[1] > mid:
            out[1] = 1
        else:
            out[1] = 0

        return out
    
        
    def _input(self):
        super()._input()

        self.__updateInputs()

        out = self.__output()

        d = 'E'
        if out[0] is 1 and out[1] is 0:
            d = 'N'
        elif out[0] is 0 and out[1] is 0:
            d = 'S'
        elif out[0] is 0 and out[1] is 1:
            d = 'W'
            
        self.setSnakeDirection(d)

    def _update(self):
        super()._update()
        if self.fit > 30:
            self.reset()
        
        if self.GetFoodEaten():
            self.count += 1
            self.fit_food += 1
        self.fit += 1

    def __sortBy(self, val):
        return val[1]
    
    def _mutate(self):
        self.snakes.sort(key = self.__sortBy, reverse = True)

        c1 = self._mix(0,1,30)
        c2 = self._mix(2,3,16)
        random.seed()
        c3 = self._mix(random.randint(4, 49), random.randint(4, 49), 2)
        c = c1 + c2 + c3 + [self.snakes[0][2]] + [self.snakes[1][2]]
        for i, item in enumerate(self.snakes):
            self.snakes[i][0] = 0
            self.snakes[i][1] = 0
            self.snakes[i][2] = c[i]

    def _mix(self, p0, p1, childs):
        child = []
        for i in range(childs):
            child.append([])
        random.seed()
        index = 0
        for item in self.snakes[p0][2]:
            for i in range(childs):
                a = random.randint(0,99)
                if a < 45:
                    child[i].append(item)
                elif a < 90:
                    child[i].append(self.snakes[p1][2][index])
                else:
                    child[i].append(random.randint(0,1))
            index += 1
            
        return child
        

    def reset(self):
        super().reset()
        self.__randDNA()
        self.snakes[self.gen[1]][0] = self.fit
        self.snakes[self.gen[1]][1] = self.fit_food
        self.gen[1] += 1
        if self.gen[1] is 50:
            self._mutate()
            print("Gen ", self.gen[0], " Food ", self.count)
            self.gen[0] += 1
            self.gen[1] = 0
            self.count = 0

        self.fit = 0
        self.fit_food = 0
        

        

if __name__ == "__main__":
    app = AIApp(width=360, height=360)
    app.mainLoop()
