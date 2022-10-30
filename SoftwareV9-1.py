import cv2
import mediapipe as mp
import time
import numpy as np
import os
import csv
import math
import time
import pywhatkit as pwk
import subprocess as sp

mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles
mp_pose = mp.solutions.pose

# V6.0
# Calculation Functions
# Finding the Distance between 2 points
def findDistance(x1, y1, x2, y2):
    dist = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return dist

# Finding the Midpoint
def midpoint(x1,x2,y1,y2,z1,z2):
    return ((x1+x2)/2, (y1+y2)/2, (z1+z2)/2)

# Finding the Centroid
def centroid(x1,x2,y1,y2,z1,z2):
    return ((x1+x2)/2, (y1+y2)/2, (z1+z2)/2)

# Convertion
def Convert(x,y,z):
    return (int(x), int(y), int(z))

# Calculate angle.
def findAngle(x1, y1, x2, y2):
    theta = math.acos((y2 - y1) * (-y1) / (math.sqrt(
        (x2 - x1) ** 2 + (y2 - y1) ** 2) * y1))
    degree = int(180 / math.pi) * theta
    return degree

def time_convert(sec):
  mins = sec // 60
  sec = sec % 60
  hours = mins // 60
  mins = mins % 60
  print("Time Lapsed = {0}:{1}:{2}".format(int(hours),int(mins),sec))

# For webcam input:
cap = cv2.VideoCapture(0)

# used to record the time when we processed last frame
prev_frame_time = 0
 
# used to record the time at which we processed current frame
new_frame_time = 0

start = 0.0
end  = 0.0
taken = 0.0

with mp_pose.Pose(
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5) as pose:
  while (cap.isOpened()):
    success, image = cap.read()

    if not success:
      print("Ignoring empty camera frame.")
      # If loading a video, use 'break' instead of 'continue'.
      continue
    
    gray=image

    # font which we will be using to display FPS
    font = cv2.FONT_HERSHEY_SIMPLEX
    # time when we finish processing for this frame
    new_frame_time = time.time()

    # Calculating the fps
 
    # fps will be number of frame processed in given time frame
    # since their will be most of time error of 0.001 second
    # we will be subtracting it to get more accurate result
    fps = 1/(new_frame_time-prev_frame_time)
    prev_frame_time = new_frame_time
 
    # converting the fps into integer
    fps = int(fps)
 
    # converting the fps to string so that we can display it on frame
    # by using putText function
    fps = str(fps)
 
    # putting the FPS count on the frame
    cv2.putText(gray, fps, (7, 70), font, 3, (100, 255, 0), 3, cv2.LINE_AA)
 
    # displaying the frame with fps
    cv2.imshow('frame', gray)

    # To improve performance, optionally mark the image as not writeable to
    # pass by reference.
    image.flags.writeable = False
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = pose.process(image)

    # Configuring Landmarks
    point = results.pose_landmarks

    # Creating a Bounding Box
    # bbox = cv2.boundingRect(results)

    if not point:
      continue
    # V6.0
    # # Getting the number of coordinates
    # num_coords = len(point.landmark)

    # # Creating a CSV
    # landmarks = ['class']
    # for val in range(1, num_coords+1):
    #   landmarks += ['x{}', format(val), 'y{}', format(val), 'z{}', format(val), 'v{}', format(val)]
    
    # V6.0
    #capturing the Landmarks
    left_x = point.landmark[11].x
    left_y = point.landmark[11].y
    left_z = point.landmark[11].z
    right_x = point.landmark[12].x
    right_y = point.landmark[12].y
    right_z = point.landmark[12].z
    hip_l_x = point.landmark[23].x
    hip_l_y = point.landmark[23].y
    hip_l_z = point.landmark[23].z
    hip_r_x = point.landmark[24].x
    hip_r_y = point.landmark[24].y
    hip_r_z = point.landmark[24].z

    # Calculating the Distance between the Shoulder points
    length = findDistance(left_x, left_y, right_x, right_y)
    actual = -length*100+90
    true = int(actual)

    # Calculating the centroid
    middle_top = midpoint(left_x, right_x, left_y, right_y,left_z, right_z)

    middle_bottom = midpoint(hip_l_x, hip_r_x, hip_l_y, hip_r_y, hip_l_z, hip_r_z)
    
    middle_middle = centroid(middle_top[0], middle_bottom[0], middle_top[1], middle_bottom[1], middle_top[2], middle_bottom[2])

    #intCentroid = Convert(middle_middle[0], middle_middle[1], middle_middle[2])


    # Drawing the coordinate
    # getting the Coordinates
    mtx = int(middle_top[0]*640)
    mty = int(middle_top[1]*480)
    mbx = int(middle_bottom[0]*640)
    mby = int(middle_bottom[1]*480)

    # Center coordinates
    c1x = middle_middle[0]
    c1y = middle_middle[1]
    cx = int(c1x*640)
    cy = int(c1y*480)
    c_c = (cx, cy)
 
    # Radius of circle
    radius = 5

    # Red color in BGR
    color = (0, 0, 0)
  
    # Line thickness of 1 px
    thickness = -1

    # Drawing the coordinate of the top middle point
    image = cv2.circle(image, c_c, radius, color, thickness)

    # Drawing the line of the Torso
    cv2.line(image, (mtx,mty), (mbx,mby), (255, 255, 255), thickness=2, lineType=8)
    #print(image.shape)

    # Finding the Angle in the Torso Line
    angle = findAngle(mbx,mby,mtx,mty)
    inclination = int(angle)
    inc = str(inclination)

    # Display the angle in frame
    cv2.putText(image, inc, (515, 70), font, 3, (100, 255, 0), 3, cv2.LINE_AA)

    #calculating the time taken
    if (inclination >= 0 and inclination <= 44):
      start = time.time()
      print(start)

    if (inclination >= 45 and inclination <= 84):
      end = time.time()
      taken = end - start
      time_convert(taken)
      
    if (inclination >= 85):
      if(mty >= 350):
        print('FALL = ', taken)
        if(taken <= 0.75):
          print('FALL DETECTED')
          try:
            # Sending thw WhatsApp Message.
            pwk.sendwhatmsg_instantly("+94712193931", "A Fall was Detected. Please See to it Immediately...", 10, tab_close = True)
            # Printing Success in console
            print("Message Sent...")
            
            # Error Message
          except:
            print("Error in Sending the Message...")
            
          break
        else:
          print('NO FALL DETECTED')
      else:
        print("NOT A FALL")
        

    # Final
    # Draw the pose annotation on the image.
    image.flags.writeable = True
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
    
    mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS, landmark_drawing_spec=mp_drawing_styles.get_default_pose_landmarks_style())

    # Flip the image horizontally for a selfie-view display.
    #cv2.imshow('MediaPipe Pose', cv2.flip(image, 1))
    cv2.imshow('MediaPipe Pose', image)
    #print(fps)
    #print(left_z)
    #print(true, "cm")
    #print(int(left_x*10), int(middle_top[0]*10), int(right_x*10))
    #print('x = ', intCentroid.x, 'y = ', intCentroid.y, 'z = ', intCentroid.z)
    #print('MTX = ', mtx, '  MTY = ', mty, 'Angle = ', inclination)
    if cv2.waitKey(5) & 0xFF == 27:
      break
cap.release()