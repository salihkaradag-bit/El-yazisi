import cv2
import mediapipe as mp
import numpy as np
import time
from collections import deque

print("Kamera başlatılıyor...")
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Kamera açılamadı!")
    exit()

print("Kamera açıldı!")

# Pencereyi hemen oluştur
cv2.namedWindow("Akilli Tahta", cv2.WINDOW_NORMAL)
cv2.namedWindow("Tuval", cv2.WINDOW_NORMAL)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

canvas = np.zeros((600, 800, 3), dtype=np.uint8) + 255
prev_x, prev_y = None, None

hand_history = deque(maxlen=15)
last_save = 0

def get_fingers(landmarks):
    fingers = []
    if landmarks[4].x < landmarks[3].x:
        fingers.append(1)
    else:
        fingers.append(0)
    for tip in [8, 12, 16, 20]:
        if landmarks[tip].y < landmarks[tip-2].y:
            fingers.append(1)
        else:
            fingers.append(0)
    return fingers

print("="*50)
print("AKILLI TAHTA BAŞLATILDI!")
print("="*50)
print("Isaret+Orta parmak acik : YAZ")
print("Yumruk : SIL")
print("Bas+Serce parmak acik : TEMIZLE")
print("El salla : KAYDET")
print("'q' : CIKIS")
print("'s' : MANUEL KAYDET")
print("'c' : MANUEL TEMIZLE")
print("="*50)

# İlk kareyi al ve göster
ret, frame = cap.read()
if ret:
    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (800, 600))
    cv2.imshow("Akilli Tahta", frame)
    cv2.imshow("Tuval", canvas)
    cv2.waitKey(100)
    print("Pencereler açıldı!")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Görüntü alınamadı!")
        continue
    
    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (800, 600))
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)
    
    status = "El yok"
    color = (0, 0, 255)
    
    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
            
            h, w, _ = frame.shape
            landmarks = hand.landmark
            
            fingers = get_fingers(landmarks)
            
            index_x = int(landmarks[8].x * w)
            index_y = int(landmarks[8].y * h)
            middle_x = int(landmarks[12].x * w)
            middle_y = int(landmarks[12].y * h)
            draw_x = (index_x + middle_x) // 2
            draw_y = (index_y + middle_y) // 2
            palm_x = int(landmarks[0].x * w)
            palm_y = int(landmarks[0].y * h)
            
            hand_history.append(palm_x)
            if len(hand_history) >= 10:
                movement = max(hand_history) - min(hand_history)
                if movement > 200 and time.time() - last_save > 2:
                    filename = f"not_{time.strftime('%Y%m%d_%H%M%S')}.png"
                    cv2.imwrite(filename, canvas)
                    print(f"KAYDEDILDI: {filename}")
                    last_save = time.time()
            
            if fingers[1] == 1 and fingers[2] == 1 and fingers[0] == 0 and fingers[3] == 0 and fingers[4] == 0:
                status = "YAZI MODU"
                color = (0, 255, 0)
                cv2.circle(frame, (draw_x, draw_y), 10, (0, 255, 0), -1)
                
                if prev_x is not None and prev_y is not None:
                    cv2.line(canvas, (prev_x, prev_y), (draw_x, draw_y), (0, 0, 0), 4)
                prev_x, prev_y = draw_x, draw_y
            
            elif sum(fingers) == 0:
                status = "SILGI MODU"
                color = (0, 165, 255)
                cv2.circle(frame, (palm_x, palm_y), 25, (0, 0, 255), -1)
                cv2.circle(canvas, (palm_x, palm_y), 25, (255, 255, 255), -1)
                prev_x, prev_y = None, None
            
            elif fingers[0] == 1 and fingers[4] == 1 and fingers[1] == 0 and fingers[2] == 0 and fingers[3] == 0:
                status = "TEMIZLENIYOR!"
                color = (255, 0, 255)
                canvas[:] = (255, 255, 255)
                prev_x, prev_y = None, None
                print("Tuval temizlendi!")
            
            else:
                status = "BEKLEMEDE"
                color = (255, 255, 0)
                prev_x, prev_y = None, None
    
    canvas_gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(canvas_gray, 200, 255, cv2.THRESH_BINARY_INV)
    mask_inv = cv2.bitwise_not(mask)
    
    frame_bg = cv2.bitwise_and(frame, frame, mask=mask_inv)
    canvas_fg = cv2.bitwise_and(canvas, canvas, mask=mask)
    combined = cv2.add(frame_bg, canvas_fg)
    
    cv2.rectangle(combined, (0, 0), (800, 40), (50, 50, 50), -1)
    cv2.putText(combined, status, (10, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
    cv2.putText(combined, "Q:Cikis | S:Kaydet | C:Temizle", (500, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
    
    cv2.imshow("Akilli Tahta", combined)
    cv2.imshow("Tuval", canvas)
    
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('s'):
        filename = f"not_{time.strftime('%Y%m%d_%H%M%S')}.png"
        cv2.imwrite(filename, canvas)
        print(f"KAYDEDILDI: {filename}")
    elif key == ord('c'):
        canvas[:] = (255, 255, 255)
        prev_x, prev_y = None, None
        print("Tuval temizlendi!")

cap.release()
cv2.destroyAllWindows()
print("Program kapatildi.")