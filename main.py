import cv2
import mediapipe as mp

from core.hand_tracker import create_hand_tracker
from core.mouse_controller import MouseController
from core.gesture_detector import GestureDetector
from core.scroll_controller import ScrollController
from core.media_controller import MediaController

# Initialize
tracker = create_hand_tracker()
mouse = MouseController()
gesture = GestureDetector()
scroll = ScrollController()
media = MediaController()

# Camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not found")
    exit()

timestamp = 0

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    result = tracker.detect_for_video(
        mp_image,
        timestamp
    )

    timestamp += 33

    if result.hand_landmarks:

        hand = result.hand_landmarks[0]

        h, w, _ = frame.shape

        # Draw landmarks
        for lm in hand:
            x = int(lm.x * w)
            y = int(lm.y * h)
            cv2.circle(frame, (x, y), 4, (0, 255, 0), -1)

        index = hand[8]

        action = gesture.update(hand)

        if action == "scroll":

            scroll.scroll(index.y)

        else:

            scroll.reset()

            mouse.move(index.x, index.y)

            if action == "click":
                mouse.left_click()

            elif action == "drag_start":
                mouse.start_drag()

            elif action == "drag_stop":
                mouse.stop_drag()

            elif action == "play_pause":
                media.play_pause()

            elif action == "volume_up":
                media.volume_up()

            elif action == "volume_down":
                media.volume_down()

    else:
        scroll.reset()

    cv2.imshow("GestureOS", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()