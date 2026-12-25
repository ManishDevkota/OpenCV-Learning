
import cv2

# Load the image
image = cv2.imread("opencv/testing.jpg")

# Check whether image is loaded
if image is None:
    print("Image is not found")
else:
    print("Image is loaded")

    # Resize the image
    resize = cv2.resize(image, (300, 300))

    # Display the resized image
    cv2.imshow("Resized Image", resize)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
