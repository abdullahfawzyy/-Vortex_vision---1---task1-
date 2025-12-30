import cv2

cap = cv2.VideoCapture(0)
rotstate = 0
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
    if rotstate == 1:
        frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
    elif rotstate == 2:
        frame = cv2.rotate(frame, cv2.ROTATE_180)
    elif rotstate == 3:
        frame = cv2.rotate(frame, cv2.ROTATE_90_COUNTERCLOCKWISE)
    if not check:
        print("can not recieve any frames")
        break
    #show the image 
    cv2.imshow('webcam feed', frame)
    #wait for 1 milli second for a keypress
    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break
    elif key == ord('r'):
        rotstate = ((rotstate + 1) % 4)

#the release stops the video feed 
cap.release()
#destotry closes all the gui opened 
cv2.destroyAllWindows()