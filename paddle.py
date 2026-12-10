from turtle import Turtle

class Paddle(Turtle):

    def __init__(self,x_position,y_position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(x_position,y_position)

    def move_paddle_up(self):
        y_coordinate = self.ycor() + 10
        self.goto(x=self.xcor(), y=y_coordinate)

    def move_paddle_down(self):
        y_coordinate = self.ycor() - 10
        self.goto(x=self.xcor(), y=y_coordinate)