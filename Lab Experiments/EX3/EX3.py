import cv2

img = cv2.imread("ex3_input.jpg")

if img is None:
    print("Error: Image not found!")
    exit()

nearest = cv2.resize(img, None, fx=2, fy=2,
                     interpolation=cv2.INTER_NEAREST)

bilinear = cv2.resize(img, None, fx=2, fy=2,
                      interpolation=cv2.INTER_LINEAR)

bicubic = cv2.resize(img, None, fx=2, fy=2,
                     interpolation=cv2.INTER_CUBIC)

cv2.imshow("Original Image", img)
cv2.imshow("Nearest Neighbour", nearest)
cv2.imshow("Bilinear Interpolation", bilinear)
cv2.imshow("Bicubic Interpolation", bicubic)

cv2.imwrite("nearest.jpg", nearest)
cv2.imwrite("bilinear.jpg", bilinear)
cv2.imwrite("bicubic.jpg", bicubic)

cv2.waitKey(0)
cv2.destroyAllWindows()
