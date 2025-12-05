class PTZControllerBase:
    """
    Base interface for PTZ controllers.
    Any PTZ implementation (mock, ONVIF, etc.) should subclass this.
    """

    def move(self, pan_speed: float, tilt_speed: float, zoom_speed: float = 0.0):
        raise NotImplementedError

    def stop(self):
        raise NotImplementedError
