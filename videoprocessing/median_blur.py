import cv2
image = cv2.imread("opencv/filtering and blurring/filtering and blurring/gaussian_blur.py/3d.webp")
if image is  None:
    print(" failed to image loading ")
else:
 blurred= cv2.medianBlur(image, 5)
cv2.imshow("original blur image",image)
cv2.imshow("after  median_blur",blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()

