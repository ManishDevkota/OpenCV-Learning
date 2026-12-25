import cv2
image = cv2.imread("testing.jpg")
if image is None:
    print("error Imag is not found")
else:
    print ("image is loaded sucessfully")
    
cv2.imshow("manish",image)
cv2.waitkey(0)
cv2.destroyAllWindows()