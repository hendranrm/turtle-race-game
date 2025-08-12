from turtle import Turtle, Screen

luna = Turtle()

screen = Screen()

def move_forward():
    luna.forward(20)
    
def move_backward():
    luna.back(20)

def turn_right():
    luna.right(20)
    
def turn_left():
    luna.left(20)
    
def clockwise():
    luna.circle(radius=-50, extent=20)
    
def anti_clockwise():
    luna.circle(radius=50, extent=20)
    
def clear_screen():
    luna.clear()
    
def backhome():
    luna.penup()
    luna.home()
    luna.pendown()

screen.title("Art with turtle Luna!")

screen.setup(width=500, height=500)

screen.listen()

screen.onkey(fun=move_forward, key="w")
screen.onkey(fun=move_backward, key="s")
screen.onkey(fun=turn_left, key="a")
screen.onkey(fun=turn_right, key="d")
screen.onkey(fun=clockwise, key="e")
screen.onkey(fun=anti_clockwise, key="q")

screen.onkey(fun=clear_screen, key="c")
screen.onkey(fun=backhome, key="h")
    
screen.exitonclick()