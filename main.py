import cv2

stream = cv2.VideoCapture(0)

if not stream.isOpened():
    #If camera is not detected, print error message

    print("No camera detected")
    exit()

while True:
    #Return frame from camera stream
    ret, frame = stream.read()

    if not ret:
    #if frame is not returned, print error message
        print("Failed to grab frame")
        break

    cv2.imshow("Camera Feed", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

stream.release()
cv2.destroyAllWindows()