from PIL import Image

# Open an image
image = Image.open("example.jpg")

# Rotate by 90 degrees
rotated_image = image.rotate(90)   # counter-clockwise
rotated_image.show()

# Save rotated image
rotated_image.save("rotated_example.jpg")
