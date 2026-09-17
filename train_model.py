#!/usr/bin/env python
# coding: utf-8

# In[11]:


from ultralytics import YOLO
import torch
import os

device = "cuda" if torch.cuda.is_available() else "cpu"
print("Using device:", device)

base_dir = os.path.dirname(os.path.abspath(__file__))
print(base_dir)
data_yaml = os.path.join(base_dir, "dataset", "combined", "data.yaml")
print(data_yaml)
model = YOLO("yolov8s.pt")

model.train(
    data=data_yaml,
    epochs=100,
    imgsz=640,
    batch=4,
    fraction=1.0,
    device=device,
    workers=0,
    project=os.path.join(base_dir, "models"),
    name="safety_model_strong",
    pretrained=True,
    patience=25,
    cos_lr=True,
    plots=True,
)

print("Training finished.")


# In[ ]:




