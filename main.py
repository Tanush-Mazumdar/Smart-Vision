import cv2
from detector import detect
from distance import estimate_distance
from direction import get_direction
from voice import speak
import time

cap = cv2.VideoCapture(0)
last_spoken = {}
cooldown = 2

while True:
    _, frame = cap.read()
    if not _:
        break
    results = detect(frame)
    annotated_frame = frame.copy()
    for result in results:

        for box in result.boxes:

            x1, y1, x2, y2 = map(
            int,
            box.xyxy[0]
        )

        width = x2 - x1
        height = y2 - y1

        area = width * height

        distance = estimate_distance(area)
        center_x = (x1 + x2) // 2
        direction = get_direction(center_x, frame.shape[1])

        class_id = int(box.cls[0])

        name = result.names[class_id]

        label = (
            f"{name} is {distance} "
            f"on {direction}"                
                 )
        
        message = (
            f"{name} is "
            f"{distance} "
            f"on {direction}"
        )
        current_time = time.time()
        if name not in last_spoken:
            print("FIRST TIME:", message)

            speak(message)
            last_spoken[name] = current_time
        elif current_time - last_spoken[name] > cooldown:

            print("COOLDOWN PASSED:", message)
            speak(message)
            last_spoken[name] = current_time

        cv2.rectangle(
            annotated_frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        cv2.putText(
            annotated_frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 0),
            2
        )

    cv2.imshow(
        "Smart Vision",
        annotated_frame
    )
    if cv2.waitKey(1) == 27:
        break
cap.release()
cv2.destroyAllWindows()