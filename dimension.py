import cv2
image = cv2.imread("testing.jpg")
if image is not None:
    print(image.shape)
    
else:
    print("could not laod iamge")