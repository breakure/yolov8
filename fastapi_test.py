from fastapi import FastAPI, UploadFile, File, Query
from fastapi.responses import JSONResponse, FileResponse
from ultralytics import YOLO
import cv2
import numpy as np
import os
from io import BytesIO
from PIL import Image
import uvicorn

app = FastAPI(title="图片上传接口")

model = YOLO("yolov8n.pt")

# 保存图片的文件夹
SAVE_DIR = "./upload_images"
os.makedirs(SAVE_DIR, exist_ok=True)

@app.post("/detect", response_class=JSONResponse)
async def upload_single_img(file: UploadFile = File(..., description="上传一张图片")):
    """单张图片上传接口"""
    # 校验文件后缀
    allow_suffix = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
    filename = file.filename
    suffix = os.path.splitext(filename)[1].lower()

    if suffix not in allow_suffix:
        return {"code": 400, "msg": "只允许 jpg/png/jpeg/bmp/webp 图片格式"}
    
    image_bytes = await file.read()
    img_array = np.frombuffer(image_bytes,dtype=np.uint8)
    cv_image = cv2.imdecode(img_array,cv2.IMREAD_COLOR)

    results = model(cv_image)[0]

    detections = []
    for box in results.boxes:
        x1, y1, x2, y2 = box.xyxy[0].tolist()
        confidence = float(box.conf[0])
        class_id = int(box.cls[0])
        class_name = results.names[class_id]

        detections.append({
            "class": class_name,
            "confidence": round(confidence,3),
            "bbox": [round(x1),round(y1),round(x2),round(y2)]
        })

    # # 拼接保存路径
    # save_path = os.path.join(SAVE_DIR, filename)

    # # 写入本地文件
    # with open(save_path, "wb") as f:
    #     f.write()

    return {
        "filename": file.filename,
        "num_objects": len(detections),
        "detections": detections
    }

@app.get("/show/{filename}")
async def show_img(filename:str):
    file_path = os.path.join(SAVE_DIR, filename)
    return FileResponse(file_path)

if __name__ == "__main__":
    uvicorn.run(app="main:app", host="127.0.0.1", port=8000)
