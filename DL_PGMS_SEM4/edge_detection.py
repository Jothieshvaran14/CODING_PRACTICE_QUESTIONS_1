import cv2
import matplotlib.pyplot as plt
img = cv2.imread(r"C:\Users\Jothi\Desktop\CODE\DL_PGMS_SEM4\soccer-ball.jpg",cv2.IMREAD_GRAYSCALE)
edges=cv2.Canny(img,50,150)
plt.imshow(edges,cmap='gray')
plt.title("ED")
plt.axis('off')
plt.show()

