from PIL import Image

# Load the image
image_path = 'f2.png'
image = Image.open(image_path)

# Convert the image to black and white
bw_image = image.convert('L')  # Convert to grayscale first
bw_image = bw_image.point(lambda x: 0 if x == 0 else 255)  # Convert everything but black to white

# Save the black and white image
bw_output_path = 'b2.png'
bw_image.save(bw_output_path)
