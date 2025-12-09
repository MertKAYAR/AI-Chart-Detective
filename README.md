# AI Data Analyst & Detective 🕵️‍♀️

Bu proje, **Streamlit** kullanılarak geliştirilmiş, veri analizi ve yapay zeka destekli grafik tanımlama özelliklerini birleştiren interaktif bir web uygulamasıdır. Kullanıcıların verilerini hızlıca görselleştirmesine ve mevcut grafik görsellerini analiz etmesine olanak tanır.

## 🚀 Özellikler

Uygulama iki ana modülden oluşmaktadır:

### 1. 📊 Veri Analizi (CSV)
Bu modül, kullanıcıların CSV formatındaki veri setlerini yükleyerek hızlıca içgörü elde etmelerini sağlar.
- **Kolay Yükleme**: Sürükle-bırak veya dosya seçme yöntemiyle CSV yükleme.
- **Veri Önizleme**: Veri setinin ilk satırlarını ve temel istatistiksel özetlerini (`describe`) görüntüleme.
- **Otomatik Tip Algılama**: Sayısal ve kategorik sütunların otomatik olarak ayrıştırılması.
- **Geniş Grafik Kütüphanesi**: Veri yapısına uygun olarak **10 farklı türde** interaktif grafik çizimi (Plotly ile):
    1.  Scatter Plot
    2.  Line Chart
    3.  Bar Chart
    4.  Box Plot
    5.  Violin Plot
    6.  Histogram
    7.  Density Heatmap
    8.  Correlation Heatmap
    9.  Area Chart
    10. Donut Chart

### 2. 🕵️‍♂️ Grafik Dedektifi (Gemini Vision)
Bu modül, **Google Gemini** yapay zeka modellerini kullanarak yüklenen grafik görsellerini analiz eder.
- **Görsel Analizi**: PNG veya JPG formatındaki grafik resimlerini yükleme.
- **Tür Tespiti**: Grafiğin tam türünü (örn: Ridgeline plot, Dendrogram) belirleme.
- **Kod Üretimi**: Grafiği R programlama dili (ggplot2) ile yeniden oluşturmak için gerekli örnek kodu sağlama.
- **Estetik Yorum**: Grafiğin renk ve tema kullanımı hakkında yapay zeka tabanlı yorumlar.

## 🛠️ Kurulum

Projeyi yerel makinenizde çalıştırmak için aşağıdaki adımları izleyin.

### Gereksinimler
Python 3.7 veya üzeri bir sürümün yüklü olduğundan emin olun.

### Kütüphanelerin Yüklenmesi
Gerekli Python kütüphanelerini yüklemek için terminalinizde şu komutu çalıştırın:

```bash
pip install streamlit pandas plotly google-generativeai pillow
```

Eğer `requirements.txt` dosyasını kullanmak isterseniz:
```bash
pip install -r requirements.txt
```

## ▶️ Kullanım

1.  Terminal veya komut satırını açın.
2.  Proje dizinine gidin.
3.  Uygulamayı başlatın:

```bash
streamlit run app.py
```

4.  Tarayıcınızda açılan adresten uygulamayı kullanmaya başlayabilirsiniz.
5.  **Not:** "Grafik Dedektifi" özelliğini kullanabilmek için Google AI Studio'dan alacağınız bir **API Anahtarına** ihtiyacınız vardır. Bu anahtarı uygulama arayüzündeki yan menüye girmeniz gerekmektedir.

## 📂 Dosya Yapısı

- `app.py`: Uygulamanın ana kaynak kodu.
- `requirements.txt`: Gerekli kütüphane listesi.
- `README.md`: Proje dokümantasyonu.

## 🤝 Katkıda Bulunma
Hataları bildirmek veya özellik önerisinde bulunmak için lütfen bir "Issue" açın veya "Pull Request" gönderin.

---
*Geliştirici: Mert*
