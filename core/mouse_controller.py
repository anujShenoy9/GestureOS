import pyautogui
from utils.smoothing import SmoothValue

pyautogui.FAILSAFE = False

SCREEN_W, SCREEN_H = pyautogui.size()


class MouseController:

    def __init__(self):

        self.smooth_x = SmoothValue(0.22)
        self.smooth_y = SmoothValue(0.22)

        self.margin = 0.12

        self.dragging = False

    def move(self, x, y):

        x = min(max(x, self.margin), 1 - self.margin)
        y = min(max(y, self.margin), 1 - self.margin)

        x = (x - self.margin) / (1 - 2 * self.margin)
        y = (y - self.margin) / (1 - 2 * self.margin)

        screen_x = x * SCREEN_W
        screen_y = y * SCREEN_H

        screen_x = self.smooth_x.update(screen_x)
        screen_y = self.smooth_y.update(screen_y)

        pyautogui.moveTo(screen_x, screen_y)

    def left_click(self):
        pyautogui.click()

    def start_drag(self):
        if not self.dragging:
            pyautogui.mouseDown()
            self.dragging = True

    def stop_drag(self):
        if self.dragging:
            pyautogui.mouseUp()
            self.dragging = False