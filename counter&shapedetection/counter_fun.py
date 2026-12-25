import cv2

img = cv2.imread("C:/Users/Dell/Desktop/museum-project/opencv/imageprocessingflowchart/sunflower.jpg")

if img is None:
    print("Image not found!")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply threshold
_, thresh = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)

# Find contours
contours, hierarchy = cv2.findContours(
    thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE
)

# Draw contours
cv2.drawContours(img, contours, -1, (0, 255, 0), 3)

print("Total contours:", len(contours))

# Display images
cv2.imshow("Threshold Image", thresh)
cv2.imshow("Contour Detection", img)

cv2.waitKey(0)
cv2.destroyAllWindows()