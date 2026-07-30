from ultralytics import YOLO
import cv2


if __name__ == '__main__':
    # 加载模型
    # model = YOLO("yolov8n.yaml")  # 从头开始构建新模型
    model = YOLO("yolov8n.pt")  # 加载预训练模型（推荐用于训练）

    # Use the model
    # results = model.train(data="coco128.yaml", epochs=3)  # 训练模型
    # results = model.val()  # 在验证集上评估模型性能
    img = cv2.imread(r"bus.jpg")
    results = model(img)  # 预测图像
    print(results)
    result = results[0]
    annotated_img = result.plot()
    cv2.imwrite('result.jpg', annotated_img)
    # success = model.export(format="onnx")  # 将模型导出为 ONNX 格式