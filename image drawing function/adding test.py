import cv2
image= cv2.imread("opencv/testing.jpg")
if image is None:
    print("oops! your image is not loaded")
else:
    
    cv2.putText(image, "HELLO MANISH DON",(50,300),cv2.FONT_HERSHEY_SIMPLEX,2.0,(255,0,0),2)
    cv2.imshow("Text with imgae",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
