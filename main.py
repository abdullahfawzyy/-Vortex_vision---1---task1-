import cv2 # type: ignore
import random
import os
import numpy as np
#output path declaration 
path = "assets/results" 

#intialize the default webcam that stands for 0 
cap = cv2.VideoCapture(0)
# Verify if the camera opened successfully
if not cap.isOpened():
    print("can not open the main webcam.")
    exit()
#declare mutliple state variables 
rotstate = 0   
viewmode = 0  
recording = False 
out = None # it will carry each frame and take it from the ram then to the be be stored permanently 
print("press q to quit")
while True:
    #check tracks if we can take frames from the camera and frame is the actual frame we get 
    check, frame = cap.read()
    #if we arent able to take feed break the loop 
    if not check:
        print("cannot recieve frames")
        break
    #i had an issue that teh camera was mirriored so i flipped it to look normal
    frame = cv2.flip(frame, 1)
    #we need to versions of he frame as we will need to rotate it 
    rawframe = frame.copy() 
    #lets apply the rotation according to the rotsate variable 
    if rotstate == 1:
        frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
    elif rotstate == 2:
        frame = cv2.rotate(frame, cv2.ROTATE_180)
    elif rotstate == 3:
        frame = cv2.rotate(frame, cv2.ROTATE_90_COUNTERCLOCKWISE)
    #applying viewmodes according to the viewmode variable     
    if viewmode == 0:  #normal
        final_output = frame
    elif viewmode == 1:#grayscale
        #we need first to convert it to grayscale then rgb to be able to stack as stacking requires that all must have the same number of channels in this case 3
        grayscale2ch = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        final_output = cv2.cvtColor(grayscale2ch, cv2.COLOR_GRAY2BGR)
    elif viewmode == 2:  #HSV
        final_output = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    elif viewmode == 3:  #the main view is 640 x480p so if we want 4 quarters each will be 320x240
        #declare the new size 
        target_size = (320, 240)
        #resieze the original view 
        orignalresized = cv2.resize(rawframe, target_size)
        # resize the rotated 
        rotated = cv2.resize(frame, target_size)
        #to be able to stack all of them must be the same channel type 3 so the current grayscale must be 3 channels instead of 1 to be able to stack them 
        img_gray_temp = cv2.cvtColor(orignalresized, cv2.COLOR_BGR2GRAY)
        img_gray = cv2.cvtColor(img_gray_temp, cv2.COLOR_GRAY2BGR)
        #HSV 
        img_hsv = cv2.cvtColor(orignalresized, cv2.COLOR_BGR2HSV)
        #stacking using numpy horizontally then vertically 
        row1 = np.hstack((orignalresized, rotated))
        row2 = np.hstack((img_gray, img_hsv))
        final_output = np.vstack((row1, row2))
    #track the recording variable 
    if recording:
        save_frame = final_output    
        #if it is recording so write the crrent frame 
        out.write(save_frame)
    #displaying the feed 
    cv2.imshow('Webcam Feed', final_output)
    #wait 1ms for a keypress 
    key = cv2.waitKey(1) & 0xFF
    #key bindings 
    if key == ord('q'):
        break
    elif key == ord('r'):
        rotstate = (rotstate + 1) % 4 #the modulus to handle if we passed the 4 state 
    elif key == ord('g'):
        viewmode = 1
    elif key == ord('h'):
        viewmode = 2
    elif key == ord('x'):
        viewmode = 3
    elif key == ord('z'):
        viewmode = 0
    elif key == ord('c'):
        #save the photo 
        randomnum = random.randint(10000, 10000000)
        filename = f"image_{randomnum}.jpg"
        fullpath = os.path.join(path, filename)
        cv2.imwrite(fullpath, final_output)
        print(f"saved photo {filename}")
    elif key == ord('s'):
        if recording:
            #stop recording if it is true 
            recording = False
            out.release() #save the file 
            print("video saved")
        else:
            #start if it was not opened 
            recording = True
            vidnum = random.randint(10000, 1000000000)
            video_name = f"video_{vidnum}.mp4"
            video_path = os.path.join(path, video_name)
            #shape measures the hight of the video running to be able to write it later and store them in h aw w 
            h, w = final_output.shape[:2]
            compressionmethod = cv2.VideoWriter_fourcc(*'mp4v') 
            #videowriter creates the video file 
            out = cv2.VideoWriter(video_path, compressionmethod, 20.0, (w, h))
            print(f"recording started: {video_path}")

#after we terminate the programs clear everything 
if out is not None:
    out.release()
cap.release()
cv2.destroyAllWindows()
