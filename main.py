#TODO 1: Create a Screen.
from turtle import Screen,Turtle
from paddle import Paddle
from ball import Ball
from scoreboard import  ScoreBoard
import time
screen = Screen()
screen.bgcolor("Black")
screen.title("The Pong Game")
screen.setup(width = 800, height = 600)
screen.tracer(0)

#TODO 2: Create and move paddle.
r_paddle = Paddle(x_position = 350,y_position = 0)
l_paddle = Paddle(x_position = -350,y_position = 0)

#TODO 3: Create a  ball and Make it move .
ball = Ball()
scoreboard  =ScoreBoard()

screen.listen()
screen.onkeypress(fun = r_paddle.move_paddle_up, key ="Up")
screen.onkeypress(fun = r_paddle.move_paddle_down, key ="Down")
screen.onkeypress(fun = l_paddle.move_paddle_up, key ="w")
screen.onkeypress(fun = l_paddle.move_paddle_down, key ="s")

x_move = 10
y_move = 10

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(ball.move_speed)

    ball.move()

    #Detect Collision with top Wall: 600 -> 300:
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    #Detect Collision with Right Paddle.
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < - 320:
        ball.bounce_x()

    #detect when Paddle misses ball
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()

    #detect when Paddle misses ball
    if ball.xcor()  < -380:
        ball.reset_position()
        scoreboard.r_point()























screen.exitonclick()