import torch
def train_model(data_yaml="data.yaml", epochs=20):
    from ultralytics import YOLO
    model = YOLO("yolov5n.pt")
    model.train(data=data_yaml, epochs=epochs)
