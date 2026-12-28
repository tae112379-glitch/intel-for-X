from PIL import Image

img = Image.open("1228/ham.jpg")
img = img.resize((300, 400))
img.show()