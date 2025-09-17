import cv2
import matplotlib.pyplot as plt

# Load the two images
image1 = cv2.imread('b1.png', 0)  # Load as grayscale
image2 = cv2.imread('b2.png', 0)  # Load as grayscale

# Check if the dimensions match
if image1.shape != image2.shape:
    # Resize image2 to match image1's dimensions
    image2 = cv2.resize(image2, (image1.shape[1], image1.shape[0]))

# Compute the absolute difference between the two images
difference = cv2.absdiff(image1, image2)

# Apply a threshold to highlight the differences
_, thresh = cv2.threshold(difference, 30, 255, cv2.THRESH_BINARY)

# Display the original images and their differences
plt.figure(figsize=(12, 6))

plt.subplot(1, 3, 1)
plt.imshow(image1, cmap='gray')
plt.title("Image 1")

plt.subplot(1, 3, 2)
plt.imshow(image2, cmap='gray')
plt.title("Image 2")

plt.subplot(1, 3, 3)
plt.imshow(thresh, cmap='gray')
plt.title("Difference")

plt.show()
