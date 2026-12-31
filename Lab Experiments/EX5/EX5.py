import cv2

# Read the colour image
img = cv2.imread("ex2_input.jpg")

# Check if image is loaded
if img is None:
    print("Error: Image not found!")
else:
    # Convert colour image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    print("Grayscale conversion of image done!")
    # Display both images
    cv2.imshow("Original Colour Image", img)
    cv2.imshow("Grayscale Image", gray)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
