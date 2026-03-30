# 👶 Bebek Sağlığı ve Kusmuk Takip Sistemi (YOLOv8)

Bu proje, bebeklerin uyku sırasında yaşayabileceği kusma (spit-up) durumlarını gerçek zamanlı olarak saptayan ve ebeveynleri sesli alarm ile uyaran bir yapay zeka çözümüdür.

## 🚀 Proje Özellikleri
- **Model:** YOLOv8s mimarisi kullanılmıştır.
- **Veri Seti:** 183 saf görsel, veri artırma (augmentation) ile toplam **422 görsel**.
- **Negatif Örnekleme:** Emzik, beyaz yastık, perdeler ve battaniyeler gibi yanıltıcı unsurlar sisteme 'kusmuk değil' olarak öğretilmiştir.
- **Zaman Filtresi:** Hatalı anlık tespitleri önlemek için 20 ardışık kare (approx. 1 sn) onay sistemi geliştirilmiştir.

## 📊 Eğitim Başarısı
Modelin eğitim sürecindeki mAP ve Loss değerleri aşağıdadır:
![Model Metrics](results_summary.png)

## 🛠️ Nasıl Çalıştırılır?
1. Depoyu klonlayın: `git clone https://github.com/kullaniciadi/repo-adi.git`
2. Gereksinimleri kurun: `pip install -r requirements.txt`
3. Uygulamayı başlatın: `python app.py`
