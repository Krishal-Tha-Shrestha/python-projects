import imageio.v2 as io
from PIL import Image

filenames = ['1.png', '2.png', '3.png']
images = []

for filename in filenames:
    with Image.open(filename) as image:
        images.append(image.convert('RGB'))

io.mimsave('movie.gif', images, duration=0.5, loop=0)KO
