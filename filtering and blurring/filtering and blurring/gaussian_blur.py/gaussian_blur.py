import cv2
image= cv2.imread("opencv/testing.jpg")
if image is None:
    print("image is not loaded")
else:
    blurred = cv2.GaussianBlur(image, (21,21),0)
    cv2.imshow("original image",image)
    cv2.imshow("blurred image",blurred)
    cv2.waitKey(0)
    cv2.destroyAllWindows()