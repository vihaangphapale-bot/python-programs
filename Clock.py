import turtle as t
import time as tm
import math as m
from datetime import datetime
import threading

def s(sec):
    hands.pensize(1)
    hands.penup()
    )
    bob.setheading(bob.towards(0, 0))
    bob.forward(50)
    bob.penup()
    bob.goto(0, 0)
    current_angle = bob.heading()
    bob.setheading(current_angle+6)
    bob.forward(400)
    bob.pendown()

bob.hideturtle()


hands = t.Turtle()
hands.speed(0)
hands.hideturtle()

running = True

def wait_for_enter():
    global running
    input("Press Enter to stop...\n")
    running = False

thread = threading.Thread(target=wait_for_enter)
thread.daemon = True
thread.start()

screen = t.Screen()
while running:
    screen.tracer(0)
    hands.clear()
    update_time()
    screen.update()
    tm.sleep(1)

try:
    t.bye()
except:
    pass