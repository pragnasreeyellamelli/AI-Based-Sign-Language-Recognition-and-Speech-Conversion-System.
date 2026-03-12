import cv2
import mediapipe as mp
import pyttsx3
import numpy as np
import time

# ---------------- Speech Engine ----------------
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ---------------- MediaPipe Setup ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()

mp_draw = mp.solutions.drawing_utils

# ---------------- Webcam ----------------
cap = cv2.VideoCapture(0)

# ---------------- Variables ----------------
gesture_counter = 0
stable_gesture = ""
sentence = ""
gesture_history = []
prev_time = 0

# ---------------- Gesture Map ----------------
gesture_map = {
    (0,0,0,0,0): "STOP",
    (0,1,0,0,0): "YES",
    (0,1,1,0,0): "PEACE",
    (1,1,1,1,1): "HELLO",
    (1,0,0,0,1): "LOVE",
    (1,1,0,0,1): "HELP",
    (0,1,1,1,0): "THANK YOU",
    (1,0,0,0,0): "GOOD",
    (0,1,1,1,1): "PLEASE"
}

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame,1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)

    landmark_list = []
    gesture = ""

# ---------------- Hand Detection ----------------
    if result.multi_hand_landmarks:

        for hand_landmarks in result.multi_hand_landmarks:

            for id,lm in enumerate(hand_landmarks.landmark):

                h,w,c = frame.shape
                cx,cy = int(lm.x*w), int(lm.y*h)

                landmark_list.append([id,cx,cy])

                cv2.putText(frame,str(id),(cx,cy),
                            cv2.FONT_HERSHEY_DUPLEX,
                            0.4,(255,255,255),1)

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

# ---------------- Finger Detection ----------------
    fingers=[]

    if len(landmark_list)!=0:

        if landmark_list[4][1] > landmark_list[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        if landmark_list[8][2] < landmark_list[6][2]:
            fingers.append(1)
        else:
            fingers.append(0)

        if landmark_list[12][2] < landmark_list[10][2]:
            fingers.append(1)
        else:
            fingers.append(0)

        if landmark_list[16][2] < landmark_list[14][2]:
            fingers.append(1)
        else:
            fingers.append(0)

        if landmark_list[20][2] < landmark_list[18][2]:
            fingers.append(1)
        else:
            fingers.append(0)

        gesture = gesture_map.get(tuple(fingers), "")

# ---------------- Gesture Stability ----------------
        if gesture!="":

            if gesture == stable_gesture:
                gesture_counter += 1
            else:
                stable_gesture = gesture
                gesture_counter = 1

            if gesture_counter == 10:

                speak(gesture)

                if gesture not in sentence:
                    sentence += gesture + " "

                gesture_history.append(gesture)

                if len(gesture_history) > 5:
                    gesture_history.pop(0)

# ---------------- Confidence ----------------
    confidence = min(gesture_counter*10,100)

# ---------------- FPS ----------------
    curr_time = time.time()
    fps = 1/(curr_time-prev_time) if prev_time!=0 else 0
    prev_time = curr_time

# ---------------- Subtitle Panel ----------------
    cv2.rectangle(frame,(0,400),(640,480),(20,20,20),-1)

    cv2.putText(frame,gesture,
                (200,450),
                cv2.FONT_HERSHEY_DUPLEX,
                2.2,(0,255,0),4)

# ---------------- Sentence ----------------
    cv2.putText(frame,"Sentence: "+sentence,
                (20,360),
                cv2.FONT_HERSHEY_DUPLEX,
                0.7,(255,255,255),2)

# ---------------- History ----------------
    cv2.putText(frame,"History: "+" ".join(gesture_history),
                (20,390),
                cv2.FONT_HERSHEY_DUPLEX,
                0.6,(200,200,200),2)

# ---------------- Title ----------------
    cv2.putText(frame,"AI SIGN LANGUAGE RECOGNITION SYSTEM",
                (60,30),
                cv2.FONT_HERSHEY_DUPLEX,
                0.8,(0,255,255),2)

# ---------------- FPS ----------------
    cv2.putText(frame,"FPS: "+str(int(fps)),
                (540,30),
                cv2.FONT_HERSHEY_DUPLEX,
                0.6,(255,255,255),2)

# ---------------- Side Dashboard Panel ----------------
    panel = np.zeros((frame.shape[0],300,3),dtype=np.uint8)

    cv2.putText(panel,"AI SIGN LANGUAGE",(40,40),
                cv2.FONT_HERSHEY_DUPLEX,0.8,(0,255,255),2)

    cv2.putText(panel,"Gesture:",(40,120),
                cv2.FONT_HERSHEY_DUPLEX,0.7,(255,255,255),1)

    cv2.putText(panel,gesture,(40,160),
                cv2.FONT_HERSHEY_DUPLEX,1,(0,255,0),2)

    cv2.putText(panel,"Confidence:",(40,230),
                cv2.FONT_HERSHEY_DUPLEX,0.7,(255,255,255),1)

    cv2.putText(panel,str(confidence)+" %",(40,260),
                cv2.FONT_HERSHEY_DUPLEX,1,(255,0,0),2)

# Animated confidence bar
    cv2.rectangle(panel,(40,290),(260,320),(60,60,60),-1)

    bar_width = int((confidence/100)*220)

    cv2.rectangle(panel,(40,290),(40+bar_width,320),(0,255,0),-1)

    cv2.putText(panel,"Sentence:",(40,350),
                cv2.FONT_HERSHEY_DUPLEX,0.7,(255,255,255),1)

    cv2.putText(panel,sentence,(40,390),
                cv2.FONT_HERSHEY_DUPLEX,0.7,(0,255,0),2)

# ---------------- Combine Camera + Panel ----------------
    combined = np.hstack((frame,panel))

    cv2.imshow("Sign Language Recognition",combined)

    key=cv2.waitKey(1)

    if key & 0xFF == 27:
        break

    if key == ord('r'):
        sentence=""

cap.release()
cv2.destroyAllWindows()