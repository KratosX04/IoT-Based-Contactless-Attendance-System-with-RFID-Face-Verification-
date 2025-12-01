# import cv2
# import numpy as np
# import os

# data_path = "dataset/"
# faces = []
# labels = []
# label_map = {}

# people = os.listdir(data_path)

# for i, person in enumerate(people):
#     label_map[i] = person
#     person_folder = os.path.join(data_path, person)

#     for img_name in os.listdir(person_folder):
#         img_path = os.path.join(person_folder, img_name)
#         img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
#         faces.append(img)
#         labels.append(i)

# faces = np.array(faces)
# labels = np.array(labels)

# model = cv2.face.LBPHFaceRecognizer_create()
# model.train(faces, labels)

# model.save("face_model.yml")
# print("Model trained and saved successfully!")
# print("Label Map:", label_map)
import cv2
import numpy as np
import os

data_path = "dataset/"
faces, labels, label_map = [], [], {}

people = os.listdir(data_path)

for i, person in enumerate(people):
    label_map[i] = person  # Assign label ID
    person_folder = f"{data_path}/{person}"
    for img in os.listdir(person_folder):
        img_path = f"{person_folder}/{img}"
        face = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        faces.append(face)
        labels.append(i)

faces, labels = np.array(faces), np.array(labels)

model = cv2.face.LBPHFaceRecognizer_create()
model.train(faces, labels)
model.save("face_model.yml")

print("Model trained & saved successfully!")
print("Label Map:", label_map)
