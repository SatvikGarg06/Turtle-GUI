import tkinter as tk

class Directions:
    UP = 1
    DOWN = 2
    RIGHT = 3
    LEFT = 4

def direction_popup(root):
    popup = tk.Toplevel(root)
    popup.title("Choose Direction")
    popup.geometry("300x200")
    popup.grab_set()

    label = tk.Label(popup, text = "Choose a Direction:")
    label.pack(pady = 10)
    direction = tk.StringVar(value = "up")
    result = tk.IntVar()
    directions = [("Up", "up"), ("Down", "down"), ("Right", "right"), ("Left", "left")]

    for text, value in directions:
        tk.Radiobutton(popup, text = text, variable = direction, value = value).pack(anchor = 'w', padx = 10)

    def submit():
        choice = direction.get()
        if choice == "up":
            result.set(Directions.UP)
        elif choice == "down":
            result.set(Directions.DOWN)
        elif choice == "left":
            result.set(Directions.LEFT)
        elif choice == "right":
            result.set(Directions.RIGHT)
        popup.destroy()

    tk.Button(popup, text = "Submit", command = submit).pack(pady = 10)
    popup.bind("<Return>", lambda event: submit())

    popup.wait_window()
    return result.get()