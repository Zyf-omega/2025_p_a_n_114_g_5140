import json
import os

# 输入和输出路径
# input_json_path = '/data2/linye/project/yolov8_bdd100k/BDD100K/labels/100k/train'
# output_txt_dir = '/data2/linye/project/yolov8_bdd100k/BDD100K/labels/100k/train_txt'
input_json_path = '/data2/linye/project/yolov8_bdd100k/BDD100K/labels/100k/val'
output_txt_dir = '/data2/linye/project/yolov8_bdd100k/BDD100K/labels/100k/val_txt'

# 类别映射，可以根据需要修改
category_map = {
    'bus': 0,
    'traffic light': 1,
    'traffic sign': 2,
    'person': 3,
    'bike': 4,
    'truck': 5,
    'motor': 6,
    'car': 7,
    'rider': 8,
    # 'train': 9,
}

category_keys_list = list(category_map.keys())  # 所有需要识别的物体名称列表

# 确保输出目录存在
os.makedirs(output_txt_dir, exist_ok=True)


def change_label_type(filename):
    """
    修改一个文件的标签类别
    :param filename: json路径
    :return:
    """
    with open(filename) as f:
        data = json.load(f)
    file_name = data.get("name")
    frames = data.get("frames")
    with open(f"{output_txt_dir}/{file_name}.txt", "w", encoding="utf-8") as out_file:
        for each_frame in frames:
            objects = each_frame.get("objects")
            for each_object in objects:
                category = each_object.get("category")
                if category not in category_keys_list:
                    continue
                bbox = each_object['box2d']
                category_id = category_map.get(category)
                xmin, ymin, xmax, ymax = bbox['x1'], bbox['y1'], bbox['x2'], bbox['y2']
                x_center = (xmin + xmax) / 2 / 1280
                y_center = (ymin + ymax) / 2 / 720
                width = (xmax - xmin) / 1280
                height = (ymax - ymin) / 720

                out_file.write(f"{category_id} {x_center} {y_center} {width} {height}\n")


# 读取BDD100K的标注文件
bdd100k_labels_list = os.listdir(input_json_path)
for label_file in bdd100k_labels_list:
    label_file_path = f"{input_json_path}/{label_file}"
    change_label_type(label_file_path)
