import cv2

# Read image
img = cv2.imread("C:/Users/Dell/Desktop/museum-project/opencv/imageprocessingflowchart/sunflower.jpg")

if img is None:
    print("Image not found!")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply Gaussian blur
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Apply Canny edge detection
canny = cv2.Canny(blur, 100, 200)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Grayscale Image", gray)
cv2.imshow("Canny Edge Detection", canny)

cv2.waitKey(0)
cv2.destroyAllWindows()
