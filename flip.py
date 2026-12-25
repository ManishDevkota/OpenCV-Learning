import cv2
image= cv2.imread("opencv/testing.jpg")
if image is None:
    print("could not open ")
else:
     horizontal=cv2.flip(image,1)
     vertical= cv2.flip(image, 0)
     both = cv2.flip(image,-1)
    
cv2.imshow("original",image)
cv2.imshow("horizontal",horizontal)
    
    
cv2.imshow("flipped vertical",vertical)
cv2.imshow("flipped both ",both)
cv2.waitKey(0)
cv2.destroyAllWindows()