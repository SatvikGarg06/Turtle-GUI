from tkinter import colorchooser, simpledialog

from utils.setup import update_info_label


def change_pen_color(root, pen):
    new_color = colorchooser.askcolor()[1]
    if new_color:
        pen.color(new_color)
    root.focus_force()

def change_pen_size(pen, info_label):
    new_size = simpledialog.askinteger("Size", "Enter New Size:")
    pen.pensize(new_size)
    update_info_label(pen, info_label)

def toggle_pen_visibility(pen, info_label):
    if pen.isdown():
        pen.penup()
    else:
        pen.pendown()
    update_info_label(pen, info_label)

def toggle_turtle_visibility(pen):
    if pen.isvisible():
        pen.hideturtle()
    else:
        pen.showturtle()

def create_stamp(pen):
    size = simpledialog.askfloat("Size", "Enter Stamp Size Relative to Turtle Size:")
    pen.shapesize(size, size)
    pen.create_stamp()
    pen.shapesize(1, 1)