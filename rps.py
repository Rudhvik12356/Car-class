import cv2
import mediapipe as mp
import random

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(1)

choices = ["Rock", "Paper", "Scissors"]

def count_fingers(hand_landmarks):

    tips = [4, 8, 12, 16, 20]
    count = 0

    # Thumb
    if hand_landmarks.landmark[tips[0]].x < hand_landmarks.landmark[tips[0]-1].x:
        count += 1

    # Other fingers
    for tip in tips[1:]:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip-2].y:
            count += 1

    return count


while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    player_move = "Show Hand"

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            fingers = count_fingers(hand_landmarks)

            # Gesture Detection
            if fingers == 0:
                player_move = "Rock"

            elif fingers == 2:
                player_move = "Scissors"

            elif fingers >= 4:
                player_move = "Paper"

            else:
                player_move = "Unknown"

    computer_move = random.choice(choices)

    cv2.putText(
        frame,
        f"Player: {player_move}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

    cv2.putText(
        frame,
        f"Computer: {computer_move}",
        (20,100),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,0,0),
        2
    )

    # Winner
    result = ""

    if player_move in choices:

        if player_move == computer_move:
            result = "Tie"

        elif (
            (player_move == "Rock" and computer_move == "Scissors")
            or
            (player_move == "Paper" and computer_move == "Rock")
            or
            (player_move == "Scissors" and computer_move == "Paper")
        ):
            result = "You Win!"

        else:
            result = "Computer Wins!"

    cv2.putText(
        frame,
        result,
        (20,150),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,255),
        2
    )

    cv2.imshow("Rock Paper Scissors", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()