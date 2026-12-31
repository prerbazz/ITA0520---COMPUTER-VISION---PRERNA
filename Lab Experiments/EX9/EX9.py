import cv2

# Read the input image
img = cv2.imread("ex1_input.jpg")

# Check if image is loaded
if img is None:
    print("Error: Image not found!")
else:
    # Get image properties
    height, width, channels = img.shape

    print("Image loaded successfully!")
    print("Width:", width)
    print("Height:", height)
    print("Number of Channels:", channels)

    # Display image
    cv2.imshow("Input Image", img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
