import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("there was a problem trying to open the main webcam ")
    exit()

print("press q to quit")

while True:
    #check variable checks if the frames are read succefully or not while frame is the image matrix  
    check, frame = cap.read()
    #check that the we can recieve frames
    #the video was flipped to i flipped it gain to fix it 
    frame = cv2.flip(frame, 1)

    if not check:
        print("can not recieve any frames")
        break
    #show the image 
    cv2.imshow('webcam feed', frame)
    #wait for 1 milli second then check if the q button was pressed or not 
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

#the release stops the video feed 
cap.release()
#destotry closes all the gui opened 
cv2.destroyAllWindows()