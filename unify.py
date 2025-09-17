from PIL import Image, ImageDraw
from skimage.measure import label, regionprops
import numpy as np

# Load the image
image_path = 'f2.png'  # Update with your image path
image = Image.open(image_path)

# Convert to RGBA to ensure it has an alpha channel
image = image.convert("RGBA")

# Convert image to numpy array for processing
image_np = np.array(image)
height, width = image_np.shape[:2]

# Initialize green mask
green_mask = np.zeros((height, width), dtype=np.uint8)

# Define the color threshold for green areas
min_green = (0, 100, 0)
max_green = (200, 255, 200)

# Create binary mask for green areas
for y in range(height):
    for x in range(width):
        r, g, b, a = image_np[y, x]
        if min_green[0] <= r <= max_green[0] and min_green[1] <= g <= max_green[1] and min_green[2] <= b <= max_green[2]:
            green_mask[y, x] = 1

# Label connected components (green clusters)
labeled_array = label(green_mask)

# Create a new image to draw unified green dots
unified_image = Image.new("RGBA", (width, height), (0, 0, 0, 255))
draw_unified = ImageDraw.Draw(unified_image)

# Iterate over each connected region
regions = regionprops(labeled_array)
for region in regions:
    # Find centroid of the region
    cy, cx = region.centroid
    # Calculate radius from bounding box
    radius = max(region.bbox[2] - region.bbox[0], region.bbox[3] - region.bbox[1]) // 2 + 5
    # Draw a larger circle for the unified region
    draw_unified.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=(0, 255, 0, 255))

# Save the unified image
unified_output_path = 'unified_green_image.png'  # Update with your desired output path
unified_image.save(unified_output_path)
