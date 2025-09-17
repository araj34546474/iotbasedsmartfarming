import numpy as np
import cv2
import matplotlib
from matplotlib import pyplot as plt
image_path = "unified_green_image.png"
img = cv2.imread(image_path)
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
lower_green = np.array([0, 200, 0], dtype=np.uint8)
upper_green = np.array([100, 255, 100], dtype=np.uint8)
mask = cv2.inRange(img_rgb, lower_green, upper_green)
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
large_contours = []
for contour in contours:
    area = cv2.contourArea(contour)
    if area > 3000:
        large_contours.append(contour)

n_trees = len(large_contours)
output_image = img_rgb.copy()
for contour in large_contours:
    (x, y), radius = cv2.minEnclosingCircle(contour)
    cv2.circle(output_image, (int(x), int(y)), int(radius) + 10, (255, 0, 0), 2)
output_path = "/content/large_trees_detected.png"
cv2.imwrite(output_path, cv2.cvtColor(output_image, cv2.COLOR_RGB2BGR))
plt.figure(figsize=(10, 10))
plt.imshow(output_image)
plt.title(f'Number of large trees: {n_trees}')
plt.axis('off')
plt.show()

print(f'Number of large trees detected: {n_trees}')