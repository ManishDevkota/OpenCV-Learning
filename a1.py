
import cv2

input_image = input("Please give the path of the image: ")

image = cv2.imread(input_image)

# Check whether image is loaded
if image is None:
    print("Error: Image not found!")
else:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    print("Do you want to see or save the image?")

    press = input("Write 'see' to see the image or 'save' to save: ")

    if press == 'save':
        output_name = input("What name do you want to save your image as? ")
        cv2.imwrite(output_name, gray)
        print("Image is saved!")

    elif press == 'see':
        cv2.imshow("Grayscaled Image", gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    else:
        print("Invalid input! Please write 'see' or 'save'.")
# hello this is my first assignment of open cv 
#