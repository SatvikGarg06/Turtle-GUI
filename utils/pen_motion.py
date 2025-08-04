from tkinter import simpledialog

from utils.setup import update_info_label


def up(pen, info_label, dist = None):
    if not dist:
        dist = simpledialog.askfloat("Distance", "Enter the distance to move up: ")
    pen.setheading(90)
    pen.forward(dist)
    update_info_label(pen, info_label)

def down(pen, info_label, dist = None):
    if not dist:
        dist = simpledialog.askfloat("Distance", "Enter the distance to move down: ")
    pen.setheading(270)
    pen.forward(dist)
    update_info_label(pen, info_label)

def right(pen, info_label, dist = None):
    if not dist:
        dist = simpledialog.askfloat("Distance", "Enter the distance to move right: ")
    pen.setheading(0)
    pen.forward(dist)
    update_info_label(pen, info_label)

def left(pen, info_label, dist = None):
    if not dist:
        dist = simpledialog.askfloat("Distance", "Enter the distance to move left: ")
    pen.setheading(180)
    pen.forward(dist)
    update_info_label(pen, info_label)

def goto(pen, info_label):
    x = simpledialog.askfloat("X", "Enter New X Value: ")
    y = simpledialog.askfloat("X", "Enter New Y Value: ")
    pen.goto(x,y)
    update_info_label(pen, info_label)

def custom_direction(pen, info_label):
    direction = simpledialog.askfloat("Direction", "Enter Direction: ")
    dist = simpledialog.askfloat("Distance", f"Enter the distance to move in direction {direction}: ")
    pen.setheading(direction)
    pen.forward(dist)
    update_info_label(pen, info_label)