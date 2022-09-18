import cv2
from cvzone.HandTrackingModule import HandDetector

detector = HandDetector(detectionCon=0.8, maxHands=2)

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

while True:
    success, image = cap.read()
    hands, image = detector.findHands(image)

#     if hands:
#         lmList = hands[0]['lmList']
#         print(lmList)
#         x1, y1 = lmList[5]
#         x2, y2 = lmList[17]
    
    cv2.imshow("Image", image)
    if cv2.waitKey(5) & 0xFF == 27:
      break
cap.release()
