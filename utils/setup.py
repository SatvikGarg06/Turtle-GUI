import sys
import tkinter as tk
import turtle


def get_screen_size_function(root):
    if sys.platform == "darwin":
        from AppKit import NSScreen

        def get_usable_screen_size():
            screen = NSScreen.mainScreen()
            visible_frame = screen.visibleFrame()
            width = int(visible_frame.size.width)
            height = int(visible_frame.size.height)
            return width, height
    else:
        def get_usable_screen_size():
            return root.winfo_screenwidth(), root.winfo_screenheight()
    return get_usable_screen_size

def setup():
    class Main:
        def __init__(self):
            self.root = None
            self.info_label = None

    root = tk.Tk()
    root.title("Turtle GUI")

    info_label = tk.Label(root, text = "")

    main_obj = Main()

    main_obj.root = root
    main_obj.info_label = info_label

    return main_obj

def init(root, info_label, btns):
    get_usable_screen_size = get_screen_size_function(root)
    screen_width, screen_height = get_usable_screen_size()
    root.geometry(f"{screen_width}x{screen_height}+0+0")

    info_label.place(relx = 0.5, rely = 0.02, anchor = 'center')
    canv_width = screen_width*0.99
    canv_height = screen_height*0.75
    canvas = tk.Canvas(root, width = canv_width, height = canv_height, borderwidth=3, relief='solid')
    canvas.place(relx = 0.5, rely = 0.43, anchor = 'center')

    window = turtle.TurtleScreen(canvas)
    pen = turtle.RawTurtle(window)

    pen.penup()
    pen.pensize(4)
    pen.pencolor('black')
    pen.shape('circle')
    pen.pendown()
    pen.hideturtle()
    pen.speed(10)

    update_info_label(pen, info_label)

    exit_btn = btns[-1]
    clear_btn = btns[-2]
    btns = btns[:-2]
    btns_in_row = 7
    btn_width = 1/btns_in_row
    btn_count = len(btns)
    rows = btn_count//btns_in_row + (1 if btn_count % btns_in_row else 0)
    for row in range(rows):
        for idx, btnIdx in enumerate(range(btns_in_row*row, btns_in_row*(row+1))):
            if btnIdx >= btn_count:
                break
            btns[btnIdx].place(relx = btn_width * idx + btn_width/2, rely = 0.97-((rows-row) * 0.04), relheight = 0.035, relwidth = btn_width-0.005, anchor = 's')
    
    clear_btn.place(relx = 0.5 - btn_width/2, rely = 0.985, relheight = 0.035, relwidth = btn_width-0.005, anchor='s')
    exit_btn.place(relx = 0.5 + btn_width/2, rely = 0.985, relheight = 0.035, relwidth = btn_width-0.005, anchor = 's')
    
    return window, pen

def update_info_label(pen, info_label):
    x, y = pen.pos()
    pos = f"Turtle Position: ( {round(x,2)} , {round(y,2)} )".center(40)
    pen_info = ('Pen Down' if pen.isdown() else 'Pen Up').center(20)
    direction = f"Direction: {pen.heading()}".center(30)
    pensize = f"Pen Size: {pen.pensize()}".center(25)
    info_label.config(text = f"|{pos}|{pen_info}|{direction}|{pensize}|")