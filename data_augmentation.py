import cv2 
import os
import numpy as np
# Folder where original dataset exists
dataset_path = "dataset/"  # keep this folder

# Augmented images will be added INSIDE the same user folders
augment_count = 5  # Create 5 versions per image

# Apply random augmentations
def augment_image(img):
    rows, cols = img.shape

    # 1. Rotate
    angle = np.random.randint(-25, 25)
    M = cv2.getRotationMatrix2D((cols/2, rows/2), angle, 1)
    rotated = cv2.warpAffine(img, M, (cols, rows))

    # 2. Brightness changes
    brightness = cv2.convertScaleAbs(img, alpha=1, beta=np.random.randint(-40, 40))

    # 3. Flip
    flip = cv2.flip(img, np.random.choice([-1, 0, 1]))

    # 4. Blur
    blur = cv2.GaussianBlur(img, (5,5), 0)

    return [img, rotated, brightness, flip, blur]


# Loop through dataset
for person in os.listdir(dataset_path):
    person_folder = os.path.join(dataset_path, person)
    if not os.path.isdir(person_folder):
        continue

    print(f"Processing augmentation for: {person}")

    for file in os.listdir(person_folder):
        img_path = os.path.join(person_folder, file)
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

        if img is None:
            continue

        augmented_images = augment_image(img)

        for i, new_img in enumerate(augmented_images):
            new_filename = os.path.join(person_folder, f"aug_{file}_{i}.jpg")
            cv2.imwrite(new_filename, new_img)

print(" Data augmentation complete! ")