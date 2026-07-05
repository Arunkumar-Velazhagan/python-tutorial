"""import tkinter as tk

# Create main window
window = tk.Tk()
window.title("My First Tkinter App")
window.geometry("300x200")  # Width x Height

# Add a label
label = tk.Label(window, text="Hello, Tkinter!", font=("Arial", 16))
label.pack(pady=20)

# Add a button
def say_hello():
    label.config(text="You clicked the button!")

button = tk.Button(window, text="Click Me", command=say_hello)
button.pack()

# Start the GUI
window.mainloop()"""

import tkinter as tk

#step1:add a window

root=tk.Tk()
root.title("Arunkumar Details")
root.geometry("600x300")

#step2: Add a label
label=tk.Label(root,text="Arunkumar is a Full stack Developer",font=("Arial",20))
label.pack(pady=20)

#step#: Add a Button

def on_click():

    label.config(text="Arunkumar and Jagan are Full Stack Developer")

button=tk.Button(root, text="Click Me", command=on_click)
button.pack()

#step: Start the GUI
root.mainloop()





