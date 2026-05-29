import os
import cv2

path = "./images/setteing.png"

print("存在:", os.path.exists(path))

img = cv2.imread(path)
print("読めた:", img is not None)