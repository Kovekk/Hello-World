from tkinter import *
from tkinter import ttk

# Create the root window with a title
root = Tk()
root.title("Hello World App")
# Set the window size and position it at the center of the screen
width = 300
height = 150
center_x = int(root.winfo_screenwidth() // 2) - width // 2
center_y = int(root.winfo_screenheight() // 2) - height // 2
root.geometry(f"{width}x{height}+{center_x}+{center_y}")
# Make the window non-resizable
root.resizable(False, False)
# Configure the grid layout so child widgets are centered
root.grid_columnconfigure(1, weight=1)
# Adjusted the weight to center the text. (see below comment)
root.grid_rowconfigure(1, weight=5)
# I've added an extra row to move the text up just a bit.
# The background an title bar are the same color, so some
# Adjustmets were needed to make it look centered.
root.grid_rowconfigure(2, weight=1)

# Initialize the style object
style = ttk.Style()
## Use the style object to create themes for the application
style.configure("frame.TFrame", background="#f0f0f0")
style.configure("hello_world.TLabel", background="#f0f0f0", foreground="darkblue", font=("Helvetica", 30))

# Create a main frame to hold the label and center it in the window
mainframe = ttk.Frame(root, style="frame.TFrame")
mainframe.grid(row=1, column=1, sticky=NSEW)
mainframe.grid_columnconfigure(1, weight=1)
mainframe.grid_rowconfigure(1, weight=1)

# Create a label with the text "Hello, World!" and apply the custom style
hello_label = ttk.Label(mainframe, text="Hello World!", style="hello_world.TLabel")
hello_label.grid(row=1, column=1)

# Start the Tkinter event loop
root.mainloop()