import cv2
image = cv2.imread("testing.jpg")
if image is not None:
    gray= cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Grayscale iamge ", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows
else:
    print("image is not loaded ")

    
    