import cv2
image = cv2. imread("testing.jpg")
if image is not None:
    success =  cv2.imwrite("output-python.png",image)
    if success:
        print("image saved sucessfully as 'output.png'")
    else:
        print("failed ro save ")
else:
    print("erroe: could not load sucessfully")

