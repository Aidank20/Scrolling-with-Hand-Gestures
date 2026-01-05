import cv2
import pyautogui
from cvzone.HandTrackingModule import HandDetector

# -----------------------------
# INITIALIZE HAND DETECTOR
# -----------------------------
cap = cv2.VideoCapture(0)
detector = HandDetector(maxHands=1, detectionCon=0.7)

def is_hand_closed(fingers):
    # fingers is a list of 5 values: [Thumb, Index, Middle, Ring, Pinky]
    # Closed hand = at least 3 fingers down (excluding thumb)
    return sum(fingers[1:]) <= 2

# -----------------------------
# LOOP
# -----------------------------
while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    hands, img = detector.findHands(img)  # detect hands and draw landmarks

    if hands:
        hand = hands[0]
        fingers = detector.fingersUp(hand)

        if is_hand_closed(fingers):
            pyautogui.scroll(-50)  # scroll down
            cv2.putText(img, "Closed Hand - Scrolling Down", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        else:
            pyautogui.scroll(50)   # scroll up
            cv2.putText(img, "Open Hand - Scrolling Up", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Gesture Scroll (cvzone)", img)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()