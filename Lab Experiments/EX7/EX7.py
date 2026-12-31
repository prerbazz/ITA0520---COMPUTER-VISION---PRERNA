import cv2

img = cv2.imread("ex7_input.jpg")

if img is None:
    print("Error: Image not found!")
    exit()

half = cv2.resize(img, None, fx=0.5, fy=0.5,
                  interpolation=cv2.INTER_LINEAR)

double = cv2.resize(img, None, fx=2, fy=2,
                    interpolation=cv2.INTER_LINEAR)

cv2.imshow("Original Image", img)
cv2.imshow("Half Size Image", half)
cv2.imshow("Double Size Image", double)
cv2.imwrite("half_size.jpg", half)
cv2.imwrite("double_size.jpg", double)

cv2.waitKey(0)
cv2.destroyAllWindows()
