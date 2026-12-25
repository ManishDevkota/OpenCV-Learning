import cv2
image= cv2.imread("opencv/testing.jpg")
if image is None:
    print("oops! your image is not loaded")
else:
    pt1 = (50,500)
    pt2= (600,800)
    color= (0,0,500)
    thickness= 4
    cv2.rectangle(image, pt1,pt2,color,thickness)
    cv2.imshow("image with line",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()