from turtle import Turtle

class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.penup()
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1  #this will be the sleep time which makes controls the ball speed and we use this
        #here to in crease it's speed when ever it bounces with a paddle and we will do this in "bounce_x()" method

    def move(self):
        new_x = self.xcor()+self.x_move
        new_y = self.ycor()+self.y_move
        self.goto(new_x, new_y)

    def bounce_y(self):
        self.y_move *= -1  #because if multiply with -1 it change the sign so if it colliding with upwall 
                           #it will now bounce to down or if downwall bounce up
    def bounce_x(self):
        self.x_move *= -1  #this will help in bouncing the ball when collides with tthe paddle
        self.move_speed*=0.9 #if we do 0.1*0.9=0.09 so here it decreases the sleep time so speed of ball increases
    
    def reset_pos(self):
        self.goto(0, 0)
        self.move_speed = 0.1  #And we reset it to 0.1 when ever the ball misses because it should not goto -ve
        self.bounce_x()