import matplotlib.pyplot as plt
import os

import cv2

dataset_path = r"C:\Users\My Hp\Desktop\Brain_ tumor_project\dataset"
categories = ['glioma', 'healthy', 'meningioma', 'pituitary']

images_shown = 0

plt.figure(figsize=(10, 10))

for category in categories:
    path = os.path.join(dataset_path, category)

    for img_name in os.listdir(path):
        if images_shown >= 25:
            break

        img_path = os.path.join(path, img_name)
        img = cv2.imread(img_path)

        if img is None:
            continue

        # Convert to RGB (important for matplotlib)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        plt.subplot(5, 5, images_shown + 1)
        plt.imshow(img)
        plt.title(category)
        plt.axis('off')

        images_shown += 1

    if images_shown >= 25:
        break

plt.tight_layout()
plt.show()