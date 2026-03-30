import gradio as gr
from ultralytics import YOLO
import cv2
import numpy as np

# Modeli yükle - GitHub'a yüklediğin 'best.pt' ile aynı klasörde olmalı
model = YOLO('best.pt') 

def predict(video):
    cap = cv2.VideoCapture(video)
    fps = cap.get(cv2.CAP_PROP_FPS)
    
    # --- AYARLAR ---
    CONF_THRESHOLD = 0.85
    FRAME_STREAK_REQUIRED = 20 # 20 kare süreklilik şartı
    
    streak_counter = 0
    alert_triggered = False
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break
        
        results = model.predict(frame, conf=CONF_THRESHOLD, verbose=False)
        
        has_vomit = False
        for r in results:
            if len(r.boxes) > 0:
                has_vomit = True
                break
        
        if has_vomit:
            streak_counter += 1
        else:
            streak_counter = 0
            
        if streak_counter >= FRAME_STREAK_REQUIRED:
            alert_triggered = True
            break
            
    cap.release()
    
    if alert_triggered:
        return "🔴 ACİL DURUM: KUSMUK TESPİT EDİLDİ!"
    else:
        return "🟢 DURUM NORMAL: Bebek Güvende."

# Arayüz
demo = gr.Interface(
    fn=predict,
    inputs=gr.Video(),
    outputs="text",
    title="👶 Bebek Sağlığı Takip Sistemi",
    description="YOLOv8 ve Temporal Filtering kullanarak bebek kusmuk tespiti."
)

if __name__ == "__main__":
    demo.launch()