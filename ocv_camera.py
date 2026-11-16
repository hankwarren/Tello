import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open the camera.")
    exit()

print("Camera accessed successfully! Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: failed to grab frame.")
        break

    cv2.imshow('Live Camera Feed', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
