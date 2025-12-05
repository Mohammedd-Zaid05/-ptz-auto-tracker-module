


import os
import sys
import threading
import cv2
import time
import math
import tkinter as tk
from ptz_controller_mock import PTZControllerMock
from ptz_auto_tracker import PTZAutoTracker

ptz = PTZControllerMock()
tracker = PTZAutoTracker(ptz)

# Manual control callbacks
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

def run_webcam():
    cap = None
    for idx in range(4):
        temp_cap = cv2.VideoCapture(idx)
        if temp_cap.isOpened():
            cap = temp_cap
            print(f"Opened webcam at index {idx}")
            break
        temp_cap.release()
    if cap is None:
        print("Error: Could not open any webcam at indexes 0–3. Please check your camera connection or close other apps using the camera.")
        return

    t0 = time.time()
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame from webcam.")
            break

        h, w, c = frame.shape
        # fake moving target
        cx = int(w/2 + (w/4)*math.sin(time.time() - t0))
        cy = int(h/2)
        box = (cx-50, cy-80, cx+50, cy+80)
        cv2.rectangle(frame, (box[0], box[1]), (box[2], box[3]), (0,255,0), 2)
        tracker.update(box, frame.shape)
        cv2.imshow("PTZ Auto Tracker Mock Demo", frame)
        if cv2.waitKey(1) == 27:
            break
    cap.release()
    cv2.destroyAllWindows()

# Start webcam thread
webcam_thread = threading.Thread(target=run_webcam, daemon=True)
webcam_thread.start()

# Tkinter GUI for manual control
root = tk.Tk()
root.title("PTZ Manual Control")
tk.Button(root, text="Pan Left", width=15, command=pan_left).grid(row=1, column=0)
tk.Button(root, text="Pan Right", width=15, command=pan_right).grid(row=1, column=2)
tk.Button(root, text="Tilt Up", width=15, command=tilt_up).grid(row=0, column=1)
tk.Button(root, text="Tilt Down", width=15, command=tilt_down).grid(row=2, column=1)
tk.Button(root, text="Zoom In", width=15, command=zoom_in).grid(row=1, column=1)
tk.Button(root, text="Zoom Out", width=15, command=zoom_out).grid(row=3, column=1)
tk.Button(root, text="Stop", width=15, command=stop).grid(row=4, column=1)
root.mainloop()
