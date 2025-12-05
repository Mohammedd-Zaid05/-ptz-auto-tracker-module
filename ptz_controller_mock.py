from ptz_controller_base import PTZControllerBase

class PTZControllerMock(PTZControllerBase):
    def move(self, pan_speed: float, tilt_speed: float, zoom_speed: float = 0.0):
        print(f"[PTZ-MOCK] MOVE pan={pan_speed:.3f}, tilt={tilt_speed:.3f}, zoom={zoom_speed:.3f}")

    def stop(self):
        print("[PTZ-MOCK] STOP")
