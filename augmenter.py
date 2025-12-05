import albumentations as A
from PIL import Image
import numpy as np

def apply_augmentations(image_path):
    image = np.array(Image.open(image_path))
    transform = A.Compose([
        A.HorizontalFlip(p=0.5),
        A.RandomBrightnessContrast(p=0.2),
        A.Rotate(limit=15, p=0.5)
    ])
    augmented = transform(image=image)['image']
    return Image.fromarray(augmented)
