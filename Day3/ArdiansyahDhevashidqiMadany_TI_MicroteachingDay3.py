import cv2
import numpy

# print(f"OpenCV Version : {cv2.__version__}")
# print(f"Numpy Version : {numpy.__version__}")


# Membaca gambar
# img = cv2.imread('MicroteachingDay3/gambar.jpeg')
# cv2.imshow('Microteaching Day3', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


#  Akses Video real-time

# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()
#     # Tinggi, Lebar, _ = frame.shape
#     # print(f"Tinggi: {Tinggi} | Lebar: {Lebar}")
#     # 480 x 640
#     # Resolusi = (320, 240) # (Lebar, Tinggi)
#     # frameResize = cv2.resize(frame, Resolusi)
#     # flipFrame = cv2.flip(frame, -1) # FLip (-1) Vertical & Horizontal, (0) Vertical, (1) Horizontal

#     rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
#     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

#     bawah_merah = numpy.array([0, 120, 70])
#     atas_merah = numpy.array([10, 255, 255])
#     mask = cv2.inRange(hsv, bawah_merah, atas_merah)
#     # mask = cv2.bitwise_and(frame, frame, mask = mask) # Menampilkan warna asli

#     cv2.imshow('Microteaching Day3', frame)
#     # cv2.imshow('Gray', gray)
#     # cv2.imshow('RGB', rgb)
#     cv2.imshow('HSV', hsv)
#     cv2.imshow('Mask', mask)

#     if cv2.waitKey(1) & 0xFF == ord('q') : 
#         break

# cap.release()
# cv2.destroyAllWindows()


# Challenge 1

# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()
#     cv2.imshow('BGR', frame)

#     rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     cv2.imshow('RGB', rgb)

#     if cv2.waitKey(1) & 0xFF == ord('q') : 
#         break

# cap.release()
# cv2.destroyAllWindows()


# Challenge 2

# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()
#     Resolusi = (320, 240) 
#     frameGray = cv2.resize(frame, Resolusi)
#     rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
#     gray = cv2.cvtColor(frameGray, cv2.COLOR_BGR2GRAY)
#     cv2.imshow('Microteaching Day3', frame)
#     cv2.imshow('RGB', rgb)
#     cv2.imshow('HSV', hsv)
#     cv2.imshow('Gray', gray)

#     if cv2.waitKey(1) & 0xFF == ord('q') : 
#         break

# cap.release()
# cv2.destroyAllWindows()


# Challange 3

# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()
#     rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#     bawah_biru = numpy.array([0, 0, 100])
#     atas_biru = numpy.array([120, 120, 255])
#     mask = cv2.inRange(rgb, bawah_biru, atas_biru)
#     mask = cv2.bitwise_and(frame, frame, mask = mask) 
#     cv2.imshow('RGB', rgb)
#     cv2.imshow('Mask', mask)

#     if cv2.waitKey(1) & 0xFF == ord('q') : 
#         break

# cap.release()
# cv2.destroyAllWindows()


# Drawing

# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()
#     Tinggi, Lebar, _ = frame.shape

#     tengah_x = int(Lebar / 2)
#     tengah_y = int(Tinggi / 2)
#     x1 = tengah_x - 100
#     x2 = tengah_x + 100
#     y1 = tengah_y - 100
#     y2 = tengah_y + 100

#     # Membuat Garis
#     cv2.line(frame, (tengah_x, 0), (tengah_x, Tinggi), (0, 0, 255), 3) # (frame, koordinat awal, koordinat akhir, Warna, Ketebalan )
#     cv2.line(frame, (0, tengah_y), (Lebar, tengah_y), (0, 0, 255), 3) 
#     cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 3)
#     cv2.circle(frame, (tengah_x, tengah_y), 7, (0, 255, 0), -1) # (frame, titik tengah, radius, warna, ketebalan(-1 untuk full))
#     cv2.circle(frame, (tengah_x, tengah_y), 100, (0, 255, 0), 3) # (frame, titik tengah, radius, warna, ketebalan(-1 untuk full))
#     cv2.putText(frame, "Halo Dunia" ,(tengah_x - 100, tengah_y - 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3) # (frame, string, titik awal, font, size, warna, ketebalan)
#     cv2.putText(frame, "Ardiansyah Dhevashidqi Madany" ,(10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3) # (frame, string, titik awal, font, size, warna, ketebalan)
#     cv2.imshow('Microteaching Day3', frame)

#     if cv2.waitKey(1) & 0xFF == ord('q') : 
#         break

# cap.release()
# cv2.destroyAllWindows()


# Challenge 4

# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()
#     cv2.putText(frame, "Ardiansyah Dhevashidqi Madany" ,(10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)
#     cv2.putText(frame, "S1 Teknik Informatika" ,(10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)
#     cv2.imshow('Microteaching Day3', frame)
#     if cv2.waitKey(1) & 0xFF == ord('q') : 
#         break

# cap.release()
# cv2.destroyAllWindows()

# Contour

# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()

#     hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

#     bawah_merah = numpy.array([0, 120, 70])
#     atas_merah = numpy.array([10, 255, 255])
#     mask = cv2.inRange(hsv, bawah_merah, atas_merah)
    
#     contours, hierarchy = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

#     for cnt in contours:
#         minimal_contur = 200
#         contour = cv2.contourArea(cnt)
#         if contour >= minimal_contur :
#             x, y, w, h = cv2.boundingRect(cnt)
#             print(f"X: {x} | Y: {y}")
#             cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 3)

#     cv2.imshow('Microteaching Day3', frame)

#     if cv2.waitKey(1) & 0xFF == ord('q') : 
#         break

# cap.release()
# cv2.destroyAllWindows()

# Challenge 5 

# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()

#     rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#     bawah_biru = numpy.array([0, 0, 150])
#     atas_biru = numpy.array([120, 120, 255])
#     mask = cv2.inRange(rgb, bawah_biru, atas_biru)
    
#     contours, hierarchy = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

#     for cnt in contours:
#         minimal_contur = 200
#         contour = cv2.contourArea(cnt)
#         if contour >= minimal_contur :
#             x, y, w, h = cv2.boundingRect(cnt)
#             print(f"X: {x} | Y: {y}")
#             cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 3)

#     cv2.imshow('Microteaching Day3', frame)

#     if cv2.waitKey(1) & 0xFF == ord('q') : 
#         break

# cap.release()
# cv2.destroyAllWindows()
