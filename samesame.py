import os
import shutil
image_folder = r"C:\Users\venka\Downloads\16-05-26\New folder\images"
label_folder = r"C:\Users\venka\Downloads\16-05-26\New folder\labels"
output_folder = r"C:\Users\venka\Downloads\16-05-26\New folder\output"

images_output = os.path.join(output_folder, "images")
labels_output = os.path.join(output_folder, "labels")
os.makedirs(images_output, exist_ok=True)
os.makedirs(labels_output, exist_ok=True)
image_extensions = [".jpg", ".jpeg", ".png"]
image_files = {os.path.splitext(f)[0]: f for f in os.listdir(image_folder) if os.path.splitext(f)[1].lower() in image_extensions}
label_files = {os.path.splitext(f)[0] for f in os.listdir(label_folder) if f.endswith(".txt")}
matched_names = label_files.intersection(image_files.keys())
for name in matched_names:
    image_filename = image_files[name]
    label_filename = name + ".txt"
    shutil.copy(os.path.join(image_folder, image_filename), os.path.join(images_output, image_filename))
    shutil.copy(os.path.join(label_folder, label_filename), os.path.join(labels_output, label_filename))
print(f"Copied {len(matched_names)} matched image+label pairs to '{output_folder}'")
