import pyautogui


class ScrollController:

    def __init__(self):
        self.last_y = None
        self.dead_zone = 0.01
        self.speed = 180

    def reset(self):
        self.last_y = None

    def scroll(self, current_y):

        if self.last_y is None:
            self.last_y = current_y
            return

        dy = current_y - self.last_y

        if abs(dy) < self.dead_zone:
            return

        pyautogui.scroll(int(-dy * self.speed * 10))

        self.last_y = current_y