# preprocessing/binary_to_image.py
import numpy as np
from PIL import Image
import os

def binary_to_image(binary_path, output_path):
    with open(binary_path, 'rb') as f:
        data = f.read()

    pixels = np.frombuffer(data, dtype=np.uint8)
    size = int(np.sqrt(len(pixels)))
    image = pixels[:size*size].reshape((size, size))

    img = Image.fromarray(image)
    img = img.resize((128, 128))
    img.save(output_path)
