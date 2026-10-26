import cv2 
alg="haarcascade_frontalface_default.xml"
haar_cascade=cv2.CascadeClasifier(alg)
cam=cv2.VideoCapture(1)
while True:
    _,img=cam.read()
    grayImg=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    face=haar_cascade.detectMultiScale(grayImg,1.3,4)
    for (x,y,w,h) in face:
        cv2.rectangle(ing,(x,y),(x+w,y+h),(0,225,0),2)
    cv2.inshow("FaceDetection")