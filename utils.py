# Stub for compute_error to fix import error
def compute_error(*args, **kwargs):
    # TODO: Implement actual error computation logic
    return 0
from typing import List, Tuple, Optional

Box = Tuple[int, int, int, int]

def choose_main_target(boxes: List[Box]) -> Optional[Box]:
    if not boxes:
        return None
    largest = max(boxes, key=lambda b: (b[2]-b[0]) * (b[3]-b[1]))
    return largest

def compute_error(frame_width, frame_height, box: Box):
    fx, fy = frame_width//2, frame_height//2
    x1, y1, x2, y2 = box
    cx = (x1+x2)//2
    cy = (y1+y2)//2
    dx = cx - fx
    dy = cy - fy
    return dx, dy, cx, cy, fx, fy
