import cv2

# Read original image
img = cv2.imread("C:/Users/Dell/Desktop/museum-project/opencv/imageprocessingflowchart/sunflower.jpg")

# Check image
if img is None:
    print("Image not found!")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply threshold
threshold_value, threshold_image = cv2.threshold(
    gray, 115, 255, cv2.THRESH_BINARY
)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Grayscale Image", gray)
cv2.imshow("Threshold Image", threshold_image)

# Wait and close
cv2.waitKey(0)
cv2.destroyAllWindows()