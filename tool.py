'''import tkinter as tk 
def new_file():
    print("file created")
def open_file():
    print("file open") 
def save_file():
    print("file save")
root = tk.TK()
root.title("toolbar example")
root.geometry("600*700")
toolbar=tk.Frame(root)      '''
import tkinter as tk

# Define functions
def new_file():
    print("File created")

def open_file():
    print("File opened")

def save_file():
    print("File saved")

# Create the root window
root = tk.Tk()
root.title("Toolbar Example")
root.geometry("600x400")

# Create a frame for the toolbar
toolbar = tk.Frame(root, bg="lightgray")
toolbar.pack(side=tk.TOP, fill=tk.X)

# Create and add buttons to the toolbar
new_button = tk.Button(toolbar, text="New", command=new_file)
new_button.pack(side=tk.LEFT, padx=2, pady=2)

open_button = tk.Button(toolbar, text="Open", command=open_file)
open_button.pack(side=tk.LEFT, padx=2, pady=2)

save_button = tk.Button(toolbar, text="Save", command=save_file)
save_button.pack(side=tk.LEFT, padx=2, pady=2)

# Start the main event loop
root.mainloop()


