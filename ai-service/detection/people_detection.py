from ultralytics import YOLO
import cv2

# Load the pretrained YOLO model
model = YOLO("yolov8n.pt")

camera = cv2.VideoCapture(0)

while True:
    success, frame = camera.read()

    if not success:
        break

    results = model(frame)

    student_count = 0

    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])

            # COCO class 0 represents a person
            if class_id == 0:
                student_count += 1

    annotated_frame = results[0].plot()

    cv2.putText(
        annotated_frame,
        f"People detected: {student_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Student Counting", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()