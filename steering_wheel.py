import cv2
import mediapipe as mp
import math
import pyautogui

# Set PyAutoGUI fail-safe to prevent lockouts if you move mouse to the corner
pyautogui.FAILSAFE = True

# Using standard index 0 for Windows webcam
CAMERA_INDEX = 0

def main():
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(
        max_num_hands=2,
        min_detection_confidence=0.6,
        min_tracking_confidence=0.6
    )
    mp_draw = mp.solutions.drawing_utils

    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        print("Error: Could not open camera system. Try running terminal as Administrator.")
        return

    print("--- ENHANCED CONTROLLER LOGIC INITIATED ---")
    print("Hold both fists up like a real steering wheel. Press 'q' to quit.")

    # Tracking states to prevent key spamming
    current_steer = None  # Tracks 'a', 'd', or None
    current_pedal = None  # Tracks 'w', 's', or None

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb_frame)

        # 1. AUTHOR'S ORIGINAL UI BACKGROUND DRAWINGS
        center_x, center_y = int(w / 2), int(h / 2)
        # Blue central axis baseline
        cv2.line(frame, (center_x, 0), (center_x, h), (255, 0, 0), 1)
        cv2.line(frame, (0, center_y), (w, center_y), (255, 0, 0), 1)
        # Virtual Steering Wheel outer guidance ring
        cv2.circle(frame, (center_x, center_y), 120, (200, 200, 200), 2)

        hand_positions = []
        is_fist_list = []

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw the author's original green skeletal mesh connection points
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                # Fetch Wrist position for anchoring the wheel coordinate axis
                wrist = hand_landmarks.landmark[0]
                cx, cy = int(wrist.x * w), int(wrist.y * h)
                hand_positions.append((cx, cy))

                # AUTHOR'S POSTURE CHECK: Check if hand is a closed fist or flat open hand
                # Compares fingers to knuckles to detect tight grip state
                tips = [8, 12, 16, 20]
                knuckles = [6, 10, 14, 18]
                opened_fingers = 0
                for tip, knuckle in zip(tips, knuckles):
                    if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[knuckle].y:
                        opened_fingers += 1
                
                # If 0 or 1 finger open, it counts as a tight driving fist
                is_fist_list.append(opened_fingers <= 1)

        # 2. RUN CONTROLLER ALGORITHMS IF BOTH HANDS ARE PRESENT
        if len(hand_positions) == 2:
            p1, p2 = hand_positions[0], hand_positions[1]

            # Enforce left-to-right sorting so math coordinates don't invert when crossing center
            if p1[0] > p2[0]:
                p1, p2 = p2, p1
                is_fist_list[0], is_fist_list[1] = is_fist_list[1], is_fist_list[0]

            # Draw the author's original bright yellow link axle vector line
            cv2.line(frame, p1, p2, (0, 255, 255), 4)
            cv2.circle(frame, p1, 12, (0, 0, 255), -1) # Left pivot node
            cv2.circle(frame, p2, 12, (0, 0, 255), -1) # Right pivot node

            # Calculate vector slope angle between left and right hands
            dx = p2[0] - p1[0]
            dy = p2[1] - p1[1]
            angle = math.degrees(math.atan2(dy, dx))

            # --- ENHANCED PYAUTOGUI KEYBOARD INPUT INJECTION ---
            both_fists = is_fist_list[0] and is_fist_list[1]
            both_open = (not is_fist_list[0]) and (not is_fist_list[1])

            # A. Pedal System (W = Accelerate on Fists, S = Brake on Open Palms)
            if both_fists:
                if current_pedal != 'w':
                    if current_pedal: pyautogui.keyUp(current_pedal)
                    pyautogui.keyDown('w')
                    current_pedal = 'w'
                cv2.putText(frame, "PEDAL: ACCELERATE (W)", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            elif both_open:
                if current_pedal != 's':
                    if current_pedal: pyautogui.keyUp(current_pedal)
                    pyautogui.keyDown('s')
                    current_pedal = 's'
                cv2.putText(frame, "PEDAL: BRAKE (S)", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            else:
                if current_pedal:
                    pyautogui.keyUp(current_pedal)
                    current_pedal = None
                cv2.putText(frame, "PEDAL: NEUTRAL", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 1)

            # B. Steering System (A = Left turn angle, D = Right turn angle)
            if angle > 15: # Right tilt threshold
                if current_steer != 'd':
                    if current_steer: pyautogui.keyUp(current_steer)
                    pyautogui.keyDown('d')
                    current_steer = 'd'
                cv2.putText(frame, "STEER: RIGHT (D)", (20, 75), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 165, 255), 2)
            elif angle < -15: # Left tilt threshold
                if current_steer != 'a':
                    if current_steer: pyautogui.keyUp(current_steer)
                    pyautogui.keyDown('a')
                    current_steer = 'a'
                cv2.putText(frame, "STEER: LEFT (A)", (20, 75), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 165, 255), 2)
            else:
                if current_steer:
                    pyautogui.keyUp(current_steer)
                    current_steer = None
                cv2.putText(frame, "STEER: STRAIGHT", (20, 75), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 1)

        else:
            # Release all inputs if hands drop off the camera field entirely
            if current_pedal:
                pyautogui.keyUp(current_pedal)
                current_pedal = None
            if current_steer:
                pyautogui.keyUp(current_steer)
                current_steer = None
            cv2.putText(frame, "INTERFACE INACTIVE - RAISE BOTH HANDS", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        cv2.imshow("Virtual Steering Wheel Console", frame)
        
        # Press 'q' to shut down gracefully and release keyboard hooks
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Final cleanup fail-safe safety release
    if current_pedal: pyautogui.keyUp(current_pedal)
    if current_steer: pyautogui.keyUp(current_steer)
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
