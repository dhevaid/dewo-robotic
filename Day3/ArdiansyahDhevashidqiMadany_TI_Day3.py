import cv2
import numpy

cap = cv2.VideoCapture(0)

def getPosition(x, x1, x2) :
    posisi = ""
    if x < x1 :
        posisi = "Kiri"
    elif x < x2 :
        posisi = "Tengah"
    else :
        posisi = "Kanan"
    
    return posisi

while True:
    ret, frame = cap.read()

    Tinggi, Lebar, _ = frame.shape
    x1 = int(Lebar / 3)
    x2 = int((Lebar / 3)+x1)

    bgr2hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    bawah_pink = numpy.array([170, 30, 170])
    atas_pink = numpy.array([255, 140, 255])
    bawah_ungu = numpy.array([110, 35, 150])
    atas_ungu = numpy.array([240, 50, 255])
    mask_pink = cv2.inRange(bgr2hsv, bawah_pink, atas_pink)
    mask_ungu = cv2.inRange(bgr2hsv, bawah_ungu, atas_ungu)
    
    contours_pink, hierarchy = cv2.findContours(mask_pink, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours_ungu, hierarchy = cv2.findContours(mask_ungu, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for cnt in contours_pink:
        minimal_contur = 2000
        contour = cv2.contourArea(cnt)
        if contour >= minimal_contur :
            x, y, w, h = cv2.boundingRect(cnt)
            print(f"X: {x} | Y: {y}")
            cv2.putText(frame, getPosition(x, x1, x2) + " | Magenta", (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 3)

    for cnt in contours_ungu:
        minimal_contur = 2000
        contour = cv2.contourArea(cnt)
        if contour >= minimal_contur :
            x, y, w, h = cv2.boundingRect(cnt)
            print(f"X: {x} | Y: {y}")
            cv2.putText(frame, getPosition(x, x1, x2) + " | Ungu", (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 3)

    cv2.line(frame, (x1, 0), (x1, Tinggi), (0, 0, 255), 3)
    cv2.line(frame, (x2, 0), (x2, Tinggi), (0, 0, 255), 3)
    cv2.imshow('Microteaching Day3', frame)

    if cv2.waitKey(1) & 0xFF == ord('q') : 
        break

cap.release()
cv2.destroyAllWindows()