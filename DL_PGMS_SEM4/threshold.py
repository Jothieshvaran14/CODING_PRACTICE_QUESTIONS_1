import cv2
from matplotlib import pyplot as plt

img = cv2.imread(r"C:\Users\Jothi\Desktop\CODE\DL_PGMS_SEM4\soccer-ball.jpg",cv2.IMREAD_GRAYSCALE)

ret, thresh1 = cv2.threshold(img,127,255,cv2.THRESH_BINARY_INV)

plt.imshow(thresh1,cmap='gray',vmin=0,vmax=255)
plt.title('Binary')
plt.xticks([]),plt.yticks([])
plt.show()
