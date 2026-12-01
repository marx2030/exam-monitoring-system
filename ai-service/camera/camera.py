import cv2

# Open the default computer camera
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Camera could not be opened")
    exit()

while True:
    success, frame = camera.read()

    if not success:
        break

    cv2.imshow("Examination Monitoring Camera", frame)

    # Press Q to close the camera
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()