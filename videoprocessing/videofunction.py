import cv2

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Cannot receive video")
        break

    # Display video
    cv2.imshow("Webcam Video", frame)

    # Press q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Quiting........")
        break

# Release webcam
cap.release()
cv2.destroyAllWindows()
        