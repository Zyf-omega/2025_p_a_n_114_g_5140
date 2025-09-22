from ultralytics import YOLO

# Load a model
model = YOLO("/data2/linye/project/yolov_BDD100K/cs/yolo_source_code/yolov10-main/runs/detect/train/weights/best.pt")  # load a custom trained model

# Export the model
model.export(format="tflite", int8=True)  # export the model to TensorFlow Lite format with int8 quantization