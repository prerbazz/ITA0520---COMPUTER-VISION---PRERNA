import cv2

img = cv2.imread("ex1_input.jpg")

if img is None:
    print("Error: Image not found!")
    exit()

r90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
r180 = cv2.rotate(img, cv2.ROTATE_180)
r270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

cv2.imshow("Original Image", img)
cv2.imshow("90 Degree Rotation", r90)
cv2.imshow("180 Degree Rotation", r180)
cv2.imshow("270 Degree Rotation", r270)

cv2.imwrite("rotated_90.jpg", r90)
print("Image has been rotated 90 deg!")
cv2.imwrite("rotated_180.jpg", r180)
print("Image has been rotated 180 deg!")
cv2.imwrite("rotated_270.jpg", r270)
print("Image has been rotated2700 deg!")

cv2.waitKey(0)
cv2.destroyAllWindows()
