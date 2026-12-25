import cv2
image = cv2.imread("testing.jpg")
if image is  not None:
    cv2.imshow("Image showing ", image)
    cv2.waitKey(0) # wait  for a key 
    cv2.destroyAllWindows()#close the window
   
else:
    print ("image is loaded sucessfully")
    
1