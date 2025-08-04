import tkinter as tk
from math import cos, sin, radians
from tkinter import simpledialog

from utils.directions import Directions, direction_popup
from utils.pen_motion import up, down, right, left, goto, custom_direction
from utils.pen_utils import change_pen_color, change_pen_size, toggle_pen_visibility, toggle_turtle_visibility, \
    create_stamp
from utils.setup import setup, init, update_info_label

mainObj = setup()

root = mainObj.root
info_label = mainObj.info_label

def resistor():
    direction = simpledialog.askfloat("Direction", "Enter Direction of Resistor: ")
    pen.setheading(direction)
    pen.left(60)
    pen.forward(7.5)
    for _ in range(5):
        pen.right(120)
        pen.forward(15)
        pen.left(120)
        pen.forward(15)
    pen.right(120)
    pen.forward(7.5)
    pen.left(60)
    update_info_label(pen, info_label)

def solenoid(direction = None):
    if not direction: direction = direction_popup(root)

    radius = 10
    angle_step = 5
    height_step = 17
    turns = 5

    org_x, org_y = pen.pos()

    if direction == Directions.DOWN:
        org_x -= radius
        for angle in range(0, 360 * (turns+1), angle_step):
            x = radius * cos(radians(angle))
            y = radius * sin(radians(angle))
            z = angle / 360 * height_step
            pen.goto(org_x + x, org_y + y - z)

    elif direction == Directions.UP:
        org_x += radius
        org_y += 8.5
        for angle in range(-180, 360 * turns + 180 , angle_step):
            x = radius * cos(radians(angle))
            y = radius * sin(radians(angle))
            z = angle / 360 * height_step
            pen.goto(org_x + x, org_y + y + z)

    elif direction == Directions.LEFT:
        org_x -= radius
        for angle in range(0, 360 * turns + 180, angle_step):
            x = radius * cos(radians(angle))
            y = radius * sin(radians(angle))
            z = angle / 360 * height_step
            pen.goto(org_x + x - z, org_y + y)

    elif direction == Directions.RIGHT:
        org_x += radius + 8.5
        for angle in range(-180, 360 * turns, angle_step):
            x = radius * cos(radians(angle))
            y = radius * sin(radians(angle))
            z = angle / 360 * height_step
            pen.goto(org_x + x + z, org_y + y)
    update_info_label(pen, info_label)

def create_buttons():
    up_btn = tk.Button(root, text = "Move Up (↑)", command = lambda: up(pen, update_info_label))
    down_btn = tk.Button(root, text = "Move Down (↓)", command = lambda: down(pen, update_info_label))
    right_btn = tk.Button(root, text = "Move Right (→)", command = lambda: right(pen, update_info_label))
    left_btn = tk.Button(root, text = "Move Left (←)", command = lambda: left(pen, update_info_label))
    toggle_pen_btn = tk.Button(root, text = "Toggle Pen (P)", command = lambda: toggle_pen_visibility(pen, info_label))
    toggle_turtle_btn = tk.Button(root, text = "Toggle Turtle (T)", command = lambda: toggle_turtle_visibility(pen))
    clear_btn = tk.Button(root, text = "Clear (X)", command = lambda: pen.clear())
    resistor_btn = tk.Button(root, text = "Resistor (R)", command = resistor)
    solenoid_btn = tk.Button(root, text = "Solenoid (H)", command = solenoid)
    custom_direction_btn = tk.Button(root, text = "Custom Direction (V)", command = lambda: custom_direction(pen, info_label))
    go_to_btn = tk.Button(root, text = "Go To (G)", command = lambda: goto(pen, info_label))
    pen_size_btn = tk.Button(root, text = "Change Pen Size", command = lambda: change_pen_size(pen, info_label))
    change_color_btn = tk.Button(root, text = "Change Color (C)", command = lambda: change_pen_color(root, pen))
    stamp_btn = tk.Button(root, text = "Stamp (S)", command = lambda: create_stamp(pen))

    exit_btn = tk.Button(root, text = "QUIT (Q)", command = root.quit)


    buttons = [up_btn, down_btn, right_btn, left_btn, toggle_pen_btn, toggle_turtle_btn, resistor_btn, solenoid_btn, custom_direction_btn, go_to_btn, pen_size_btn, change_color_btn, stamp_btn]
    buttons.append(clear_btn)
    buttons.append(exit_btn)

    return buttons

def add_keybinds():
    root.bind("<Up>", lambda event: up(pen, info_label))

    root.bind("<Down>", lambda event: down(pen, info_label))

    root.bind("<Right>", lambda event: right(pen, info_label))

    root.bind("<Left>", lambda event: left(pen, info_label))

    root.bind("<p>", lambda event: toggle_pen_visibility(pen, info_label))
    root.bind("<P>", lambda event: toggle_pen_visibility(pen, info_label))

    root.bind("<t>", lambda event: toggle_turtle_visibility(pen))
    root.bind("<T>", lambda event: toggle_turtle_visibility(pen))

    root.bind("<x>", lambda event: pen.clear())
    root.bind("<X>", lambda event: pen.clear())

    root.bind("<q>", lambda event: root.quit())
    root.bind("<Q>", lambda event: root.quit())

    root.bind("<r>", lambda event: resistor())
    root.bind("<R>", lambda event: resistor())

    root.bind("<h>", lambda event: solenoid())
    root.bind("<H>", lambda event: solenoid())

    root.bind("<v>", lambda event: custom_direction(pen, info_label))
    root.bind("<V>", lambda event: custom_direction(pen, info_label))

    root.bind("<g>", lambda event: goto(pen, info_label))
    root.bind("<G>", lambda event: goto(pen, info_label))

    root.bind("<c>", lambda event: change_pen_color(root, pen))
    root.bind("<C>", lambda event: change_pen_color(root, pen))

    root.bind("<s>", lambda event: create_stamp(pen))
    root.bind("<S>", lambda event: create_stamp(pen))

btns = create_buttons()
add_keybinds()

if __name__ == '__main__':
    window, pen = init(root, info_label, btns)
    tk.mainloop()