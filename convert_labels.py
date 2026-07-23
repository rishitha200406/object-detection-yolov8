import os
import xml.etree.ElementTree as ET


print("Current folder:", os.getcwd())
print("Labels folder:", os.path.abspath("labels"))
# Folder paths
xml_folder = "annotations"
label_folder = "labels"

# Create labels folder if it doesn't exist
os.makedirs(label_folder, exist_ok=True)

# Class names
classes = ["star"]

for xml_file in os.listdir(xml_folder):
    if not xml_file.endswith(".xml"):
        continue

    tree = ET.parse(os.path.join(xml_folder, xml_file))
    root = tree.getroot()

    width = int(root.find("size/width").text)
    height = int(root.find("size/height").text)

    txt_name = os.path.splitext(xml_file)[0] + ".txt"
    txt_path = os.path.join(label_folder, txt_name)

    with open(txt_path, "w") as f:
        for obj in root.findall("object"):
            cls = obj.find("name").text

            if cls not in classes:
                continue

            cls_id = classes.index(cls)

            xmlbox = obj.find("bndbox")
            xmin = float(xmlbox.find("xmin").text)
            ymin = float(xmlbox.find("ymin").text)
            xmax = float(xmlbox.find("xmax").text)
            ymax = float(xmlbox.find("ymax").text)

            x_center = ((xmin + xmax) / 2) / width
            y_center = ((ymin + ymax) / 2) / height
            box_width = (xmax - xmin) / width
            box_height = (ymax - ymin) / height

            f.write(f"{cls_id} {x_center} {y_center} {box_width} {box_height}\n")

print("All XML files converted successfully!")