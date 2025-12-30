import cv2
import random
import os
import numpy as np

path = "assets/results"  #the directory to store the images 

# Create the folder if it doesn't exist so saving doesn't crash
if not os.path.exists(path):
    os.makedirs(path)

cap = cv2.VideoCapture(0)
rotstate = 0
viewmode = 0

if not cap.isOpened():
    print("there was a problem trying to open the main webcam ")
    exit()

while True:
    #check variable checks if the frames are read succefully or not while frame is the image matrix  
    check, frame = cap.read()
    
    if not check:
        print("can not recieve any frames")
        break

    #check that the we can recieve frames
    #the video was flipped to i flipped it again to fix it 
    frame = cv2.flip(frame, 1)
    #we need another version that wont be rotated 
    rawframe = frame.copy()

    if rotstate == 1:
        frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
    elif rotstate == 2:
        frame = cv2.rotate(frame, cv2.ROTATE_180)
    elif rotstate == 3:
        frame = cv2.rotate(frame, cv2.ROTATE_90_COUNTERCLOCKWISE)

    if viewmode == 0:  #normal
        final_output = frame

    elif viewmode == 1:  #grayscale
        final_output = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    elif viewmode == 2:  #hsv
        final_output = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    elif viewmode == 3:  #together
        #divide by 4 so the whole screen is 640x480 by dividing by 2 to get 4 quarters the new size of each is 320x240 with the same scale
        target_size = (320, 240) 
        #resize according to the required resolusion 
        #orignalresized
        orignalresized = cv2.resize(rawframe, target_size)
        rotated = cv2.resize(frame, target_size)
        #gray scale 2 channels 
        img_gray_temp = cv2.cvtColor(orignalresized, cv2.COLOR_BGR2GRAY)
        #i need to convert it to 3 channels to be able to stack them all later becasue it is orignally 2 channels 
        img_gray = cv2.cvtColor(img_gray_temp, cv2.COLOR_GRAY2BGR)
        #Hsv 
        img_hsv = cv2.cvtColor(orignalresized, cv2.COLOR_BGR2HSV)
        
        #stack them using numpy 
        row1 = np.hstack((orignalresized, rotated))
        row2 = np.hstack((img_gray, img_hsv))
        final_output = np.vstack((row1, row2))

    #show the image 
    cv2.imshow('webcam feed', final_output)
    
    #wait for 1 milli second for a keypress
    key = cv2.waitKey(1) & 0xFF
    
    #cases
    if key == ord('q'):
        break
    elif key == ord('r'):
        rotstate = ((rotstate + 1) % 4)
    elif key == ord('g'):
        viewmode = 1
    elif key == ord('h'):
        viewmode = 2
    elif key == ord('x'):
        viewmode = 3
    elif key == ord('z'):
        viewmode = 0
    elif key == ord('c'):
        #generate a random number for the image to avoid errors
        randomnum = random.randint(10000, 10000000)
        filename = f"image_{randomnum}.jpg"
        #add the file name to the directory 
        fullpath = os.path.join(path, filename)
        #save it 
        # saving final_output ensures you save exactly what you see on screen
        cv2.imwrite(fullpath, final_output) 

#the release stops the video feed 
cap.release()
#destotry closes all the gui opened 
cv2.destroyAllWindows()