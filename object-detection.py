import cv2
import time
import imutils

cam = cv2.VideoCapture(0)
time.sleep(1)

# Use a running average background to reduce false positives from noise
firstFrame = None
area = 1000
hold_frames = 5
movement_frames = 0

while True:
    _, img = cam.read()
    img = imutils.resize(img, width=500)
    text = "No Movement"

    grayImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gaussianImg = cv2.GaussianBlur(grayImg, (21, 21), 0)

    if firstFrame is None:
        firstFrame = gaussianImg.astype("float")
        continue

    cv2.accumulateWeighted(gaussianImg, firstFrame, 0.02)
    imgDiff = cv2.absdiff(gaussianImg, cv2.convertScaleAbs(firstFrame))

    threshImg = cv2.threshold(imgDiff, 30, 255, cv2.THRESH_BINARY)[1]
    threshImg = cv2.erode(threshImg, None, iterations=1)
    threshImg = cv2.dilate(threshImg, None, iterations=2)

    cnts = cv2.findContours(threshImg.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cnts = imutils.grab_contours(cnts)

    movement_found = False
    for c in cnts:
        if cv2.contourArea(c) < area:
            continue
        (x, y, w, h) = cv2.boundingRect(c)
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
        movement_found = True

    if movement_found:
        movement_frames = hold_frames
    else:
        movement_frames = max(0, movement_frames - 1)

    if movement_frames > 0:
        text = "Movement detect"

    print(text)
    cv2.putText(img, text, (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
    cv2.imshow("cameraFeed", img)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()
