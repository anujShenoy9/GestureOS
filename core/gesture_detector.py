import math
import time


class GestureDetector:

    def __init__(self):

        self.pinching = False
        self.drag_started = False
        self.pinch_start = 0

        self.media_cooldown = 1.0
        self.last_media_time = 0

    def distance(self, a, b):
        return math.sqrt(
            (a.x - b.x) ** 2 +
            (a.y - b.y) ** 2
        )

    def pinch_ratio(self, hand):

        thumb = hand[4]
        index = hand[8]
        wrist = hand[0]
        middle = hand[9]

        palm = self.distance(wrist, middle)

        return self.distance(thumb, index) / palm

    def is_extended(self, tip, pip):
        return tip.y < pip.y

    def media_ready(self):
        return time.time() - self.last_media_time > self.media_cooldown

    def media_trigger(self):
        self.last_media_time = time.time()

    def update(self, hand):

        thumb_tip = hand[4]
        thumb_ip = hand[3]

        index_up = self.is_extended(hand[8], hand[6])
        middle_up = self.is_extended(hand[12], hand[10])
        ring_up = self.is_extended(hand[16], hand[14])
        pinky_up = self.is_extended(hand[20], hand[18])

        # -------------------------
        # OPEN PALM
        # -------------------------

        if index_up and middle_up and ring_up and pinky_up:

            if self.media_ready():
                self.media_trigger()
                return "play_pause"

        # -------------------------
        # THUMB UP
        # -------------------------

        if (
            thumb_tip.y < thumb_ip.y
            and not index_up
            and not middle_up
            and not ring_up
            and not pinky_up
        ):

            if self.media_ready():
                self.media_trigger()
                return "volume_up"

        # -------------------------
        # THUMB DOWN
        # -------------------------

        if (
            thumb_tip.y > thumb_ip.y
            and not index_up
            and not middle_up
            and not ring_up
            and not pinky_up
        ):

            if self.media_ready():
                self.media_trigger()
                return "volume_down"

        # -------------------------
        # SCROLL
        # -------------------------

        if index_up and middle_up and not ring_up and not pinky_up:
            return "scroll"

        # -------------------------
        # PINCH
        # -------------------------

        ratio = self.pinch_ratio(hand)

        if ratio < 0.35:

            if not self.pinching:

                self.pinching = True
                self.drag_started = False
                self.pinch_start = time.time()

                return "click"

            elif (
                not self.drag_started
                and time.time() - self.pinch_start > 0.40
            ):

                self.drag_started = True
                return "drag_start"

        else:

            self.pinching = False

            if self.drag_started:
                self.drag_started = False
                return "drag_stop"

        return None