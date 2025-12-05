import tkinter as tk
from ptz_controller_mock import PTZControllerMock

ptz = PTZControllerMock()

# Button callbacks
def pan_left():
    ptz.move(-1, 0, 0)
def pan_right():
    ptz.move(1, 0, 0)
def tilt_up():
    ptz.move(0, 1, 0)
def tilt_down():
    ptz.move(0, -1, 0)
def zoom_in():
    ptz.move(0, 0, 1)
def zoom_out():
    ptz.move(0, 0, -1)
def stop():
    ptz.stop()

root = tk.Tk()
root.title("PTZ Manual Control")

# Layout buttons
tk.Button(root, text="Pan Left", width=15, command=pan_left).grid(row=1, column=0)
tk.Button(root, text="Pan Right", width=15, command=pan_right).grid(row=1, column=2)
tk.Button(root, text="Tilt Up", width=15, command=tilt_up).grid(row=0, column=1)
tk.Button(root, text="Tilt Down", width=15, command=tilt_down).grid(row=2, column=1)
tk.Button(root, text="Zoom In", width=15, command=zoom_in).grid(row=1, column=1)
tk.Button(root, text="Zoom Out", width=15, command=zoom_out).grid(row=3, column=1)
tk.Button(root, text="Stop", width=15, command=stop).grid(row=4, column=1)

root.mainloop()
