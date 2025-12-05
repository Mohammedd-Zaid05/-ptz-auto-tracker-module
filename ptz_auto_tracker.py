import time
from utils import compute_error
from ptz_controller_base import PTZControllerBase

class PTZAutoTracker:
    def __init__(self, ptz_controller: PTZControllerBase,
                 pan_gain=0.001, tilt_gain=0.001,
                 dead_zone=50, move_interval=0.1):
        
        self.ptz = ptz_controller
        self.pan_gain = pan_gain
        self.tilt_gain = tilt_gain
        self.dead_zone = dead_zone
        self.move_interval = move_interval
        self.last_move = 0

    def update(self, target_box, frame_shape):
        h, w = frame_shape[:2]
        now = time.time()
        if now - self.last_move < self.move_interval:
            return

        if target_box is None:
            self.ptz.stop()
            self.last_move = now
            return

        dx, dy, cx, cy, fx, fy = compute_error(w, h, target_box)

        if abs(dx) < self.dead_zone and abs(dy) < self.dead_zone:
            self.ptz.stop()
            self.last_move = now
            return

        pan_speed = -self.pan_gain * dx
        tilt_speed = self.tilt_gain * dy

        pan_speed = max(min(pan_speed, 1), -1)
        tilt_speed = max(min(tilt_speed, 1), -1)

        self.ptz.move(pan_speed, tilt_speed)
        self.last_move = now
