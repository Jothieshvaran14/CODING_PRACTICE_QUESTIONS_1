import cv2
import numpy as np
from matplotlib import pyplot as plt

img=cv2.imread('C:\\Users\\Jothi\\Desktop\\CODE\\DL_PGMS_SEM4\\soccer-ball.jpg',0)
equ=cv2.equalizeHist(img)
plt.imshow(np.hstack((img,equ)),cmap='gray')
plt.show()
