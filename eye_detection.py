from pathlib import Path
import cv2
#Defines the path to the images and the haarcascade files for face and eye detection
BASE_DIR = Path(__file__).resolve().parent

img_open = cv2.imread(str(BASE_DIR / "eyes_open.jpg"))
img_closed = cv2.imread(str(BASE_DIR / "eyes_closed.jpg"))

face_cascade = cv2.CascadeClassifier(
    str(BASE_DIR / "haarcascade/haarcascade_frontalface_default.xml")
)

eyes_cascade = cv2.CascadeClassifier(
    str(BASE_DIR / "haarcascade/haarcascade_eye.xml")
)


#Converts the images to grayscale for processing
gray_open = cv2.cvtColor(img_open, cv2.COLOR_BGR2GRAY)
gray_closed = cv2.cvtColor(img_closed, cv2.COLOR_BGR2GRAY)

#Detects faces in the images using the face cascade classifier
faces_open = face_cascade.detectMultiScale(gray_open, 1.3, 5)
faces_closed = face_cascade.detectMultiScale(gray_closed, 1.3, 5)

#Loops through the detected faces and draws rectangles around them, then detects eyes within those face regions and draws rectangles around the eyes
for (x, y, w, h) in faces_open:
 img_open = cv2.rectangle(img_open, (x, y), (x + w, y + h), (255, 0, 0), 4)

 rol_gray_open = gray_open[y:y+h, x:x+w]
 rol_img_open = img_open[y:y+h, x:x+w]

 eyes_open = eyes_cascade.detectMultiScale(rol_gray_open, 1.3, 10)

 for (ex, ey, ew, eh) in eyes_open:
  cv2.rectangle(rol_img_open, (ex, ey), (ex + ew, ey + eh), (0, 255, 0),4)

#Repeats the same process for the second image, detecting faces and eyes, and drawing rectangles around them
for (x, y, w, h) in faces_closed:
 img_closed = cv2.rectangle(img_closed, (x, y), (x + w, y + h), (255, 0, 0), 4)

 rol_gray_closed = gray_closed[y:y+h, x:x+w]
 rol_img_closed = img_closed[y:y+h, x:x+w]

 eyes_closed = eyes_cascade.detectMultiScale(rol_gray_closed, 1.3, 10)

 for (ex, ey, ew, eh) in eyes_closed:
  cv2.rectangle(rol_img_closed, (ex, ey), (ex + ew, ey + eh), (0, 255, 0),4)


#Adds text to the images indicating whether the eyes are open or closed based on the number of detected eyes
if(len(eyes_open) >= 2):
  cv2.putText(img_open, "Eyes are open!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
else:
  cv2.putText(img_open, "Eyes are closed!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)

if(len(eyes_closed) >= 2):
  cv2.putText(img_closed, "Eyes are open!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
else:
  cv2.putText(img_closed, "Eyes are closed!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)

#Displays the processed images with rectangles and text indicating the state of the eyes
cv2.imshow("Eyes open",img_open)
cv2.imshow("Eyes closed",img_closed)

#Waits for a key press and then closes the image windows
cv2.waitKey(0)
cv2.destroyAllWindows()