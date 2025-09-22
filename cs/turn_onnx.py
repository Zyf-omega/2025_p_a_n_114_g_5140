from ultralytics import YOLO

# Load a model
# model = YOLO("yolo11n.pt")  # load an official model
model = YOLO("/data2/linye/project/yolov8_bdd100k/cs/yolo_source_code/YOLOv8-main/runs/detect/train5_best_til_9_10/weights/best.pt")  # load a custom trained model

# Export the model
model.export(format="onnx")