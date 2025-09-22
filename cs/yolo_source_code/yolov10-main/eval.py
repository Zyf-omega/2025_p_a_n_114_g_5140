from ultralytics import YOLO

# Load a model
model = YOLO("/data2/linye/project/yolov_BDD100K/cs/yolo_source_code/yolov10-main/runs/detect/train/weights/best.pt")  # load a custom model
# model = YOLO("/data2/linye/project/yolov_BDD100K/cs/yolo_source_code/yolov10-main/runs/detect/train/weights/best.onnx")

# Validate the model
metrics = model.val()  # no arguments needed, dataset and settings remembered
metrics.box.map  # map50-95
metrics.box.map50  # map50
metrics.box.map75  # map75
metrics.box.maps 