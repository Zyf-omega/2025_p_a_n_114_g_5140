from ultralytics import YOLO

# Load a pretrained YOLO11n model
model = YOLO("/data2/linye/project/yolov_BDD100K/cs/yolo_source_code/yolov10-main/runs/detect/train/weights/best.pt")  # load a custom trained model

# Run inference on 'bus.jpg' with arguments
model.predict("/data2/linye/project/yolov_BDD100K/BDD100K_640/images/100k/test", save_txt=True, imgsz=320, conf=0.5)