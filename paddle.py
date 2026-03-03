from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, pos):
        super().__init__()

        #PADDLE
        self.penup()
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_wid=5, stretch_len=1)   #when turtle is created it is of size 20/20 so inorder to strecth if we have to keep 5 at width for 100
        self.setpos(pos)
    
    def go_up(self):
        new_y = self.ycor()+20
        self.goto(self.xcor(), new_y)

    def go_down(self):
        new_y = self.ycor()-20
        self.goto(self.xcor(), new_y)