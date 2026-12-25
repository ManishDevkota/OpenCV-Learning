import cv2
image = cv2. imread("opencv/testing.jpg")
if image is not None:
    #for cropping the image we use 2d array as matrix
    cropped = image[10:500,50:200]
    #  displaying cropped image 
    cv2.imshow("Original",image)
    cv2.imshow("cropped",cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()