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
model = YOLO(os.path.join(base_dir, "models", "yolov8n.pt"))

model.train(
    data=data_yaml,   #YAML file
    epochs=5,
    imgsz=320,
    batch=8,
    fraction=0.25,
    device=device,
    workers=0,
    project=os.path.join(base_dir, "models"),
    name="safety_model_combined",
    pretrained=True
)

print("Training finished.")


# In[ ]:




