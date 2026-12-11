'''import tkinter as tk
root = tk.Tk()
root.title("lineg")
root.geometry("300x300")
canvas = tk.Canvas(root, width=300, height=300)
canvas.pack()
canvas.create_line(0, 0, 300, 300, fill="red")
canvas.create_line(300, 0, 300, 300, fill="red")
root.mainloop()'''

'''import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.title("line drawing")
root.geometry("600x500")
def draw_line():
    try:
        x1 = int(entry_start_x.get())
        y1 = int(entry_start_y.get())
        x2 = int(entry_end_x.get())
        y2 = int(entry_end_y.get())
        if not(0<x1<=500 and 0<y1<=500 and 0<x2<=500):
            messagebox.showerror("Error", "Please enter valid coordinates")
            return
        canvas.create_line(x1, y1, x2, y2, fill="red")
    except
        messagebox.showerror("Error", "Please enter valid coordinates")'''

import tkinter as tk
from tkinter import messagebox

# Create root window
root = tk.Tk()
root.title("Line Drawing")
root.geometry("600x500")

# Function to draw line
def draw_line():
    try:
        x1 = int(entry_start_x.get())
        y1 = int(entry_start_y.get())
        x2 = int(entry_end_x.get())
        y2 = int(entry_end_y.get())

        # Validate coordinates
        if not (0 <= x1 <= 500 and 0 <= y1 <= 400 and
                0 <= x2 <= 500 and 0 <= y2 <= 400):
            messagebox.showerror(
                "Error", "Coordinates must be between 0 and 500 (X), 0 and 400 (Y)"
            )
            return

        # Draw line
        canvas.create_line(x1, y1, x2, y2, fill="blue", width=2)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# Create input labels and entry fields
tk.Label(root, text="Start X:").pack()
entry_start_x = tk.Entry(root)
entry_start_x.pack()

tk.Label(root, text="Start Y:").pack()
entry_start_y = tk.Entry(root)
entry_start_y.pack()

tk.Label(root, text="End X:").pack()
entry_end_x = tk.Entry(root)
entry_end_x.pack()

tk.Label(root, text="End Y:").pack()
entry_end_y = tk.Entry(root)
entry_end_y.pack()

# Create button
tk.Button(root, text="Draw Line", command=draw_line).pack(pady=10)

# Create canvas
canvas = tk.Canvas(root, width=500, height=400, bg="white")
canvas.pack(pady=10)

# Start main event loop
root.mainloop()