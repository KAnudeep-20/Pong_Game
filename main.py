from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

#SCREEN
screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong")
screen.tracer(0)   #this will off the animation  on the screen and it will not show even the paddle 
                   #for that to show we nee to refresh the screen every time and for that we write a while loop

#paddle creation
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))

#Ball creation
ball = Ball()

#scoreboard creation
scoreboard = Scoreboard()

#Paddel Movement
screen.listen()
  #right paddle
screen.onkey(r_paddle.go_up, 'Up')
screen.onkey(r_paddle.go_down, 'Down')
  #left paddle
screen.onkey(l_paddle.go_up, 'w')
screen.onkey(l_paddle.go_down, 's')


#Refreshing screen
game_is_on = True
while(game_is_on):
    time.sleep(ball.move_speed)  #this used to slow down the movement of ball
    screen.update()
    ball.move()

    #Detecting the collision with wall
    if(ball.ycor()>280 or ball.ycor()<-280):
        ball.bounce_y()

    #Detecting collision with paddle
    if((ball.distance(r_paddle)<50 and ball.xcor()>320) or (ball.distance(l_paddle)<50 and ball.xcor()<-320)):
        ball.bounce_x()

    #Detect when misses r_paddle
    if(ball.xcor()>380):
        ball.reset_pos()
        scoreboard.l_point()

    #Detect when misses l_paddle
    if(ball.xcor()<-380):
        ball.reset_pos()
        scoreboard.r_point()

screen.exitonclick()