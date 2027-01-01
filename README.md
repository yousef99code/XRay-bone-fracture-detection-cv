# 🦴 BoneScan AI: bone fracture detection

Detects suspected bone fractures in X-ray images using a YOLO26 nano object detection model, with a Streamlit web interface.

## Features
- Upload an X-ray and see the detected regions drawn on it
- Adjustable confidence threshold
- Confidence score for every detection
- Download the annotated image

## Project structure
```
├── app.py            # Streamlit app
├── best.pt           # trained weights
├── best.onnx         # exported model (optional)
├── code.ipynb        # training, validation and prediction
├── images.jpg       # training, validation and prediction
├── images(output).jpg        # training, validation and prediction
└── requirements.txt
```

## Libraries
- Ultralytics (YOLO26): training, validation, prediction and ONNX export
- Roboflow: dataset download
- OpenCV: image processing
- NumPy and pandas: data handling
- Matplotlib and Seaborn: charts
- Streamlit and Pillow: web app

## Run the app
```bash
pip install -r requirements.txt
streamlit run app.py --theme.base dark
```

## Training
- Model: `yolo26n.pt` (pretrained, fine-tuned)
- Dataset: [Roboflow](https://roboflow.com), workspace `codewithcat`, project `bone-facture-unvil`, version 1
- Environment: VS Code connected to a Google Colab T4 GPU

```python
model = YOLO("yolo26n.pt")
model.train(data=f"{dataset.location}/data.yaml", imgsz=640)
```
Keep your Roboflow API key out of the repository.

## Results
| Metric | Value |
|---|---|
| mAP50 | _add from `metrics.box.map50`_ |
| mAP50-95 | _add from `metrics.box.map`_ |

## Disclaimer
This is an educational project and not a medical device. It can miss fractures or flag healthy bone. Always consult a qualified doctor.
