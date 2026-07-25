import keyboard


class MediaController:

    def __init__(self):
        pass

    def play_pause(self):
        keyboard.send("play/pause media")

    def volume_up(self):
        keyboard.send("volume up")

    def volume_down(self):
        keyboard.send("volume down")