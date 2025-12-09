import streamlit as st
import pandas as pd
import plotly.express as px
import google.generativeai as genai
import time
from PIL import Image
import io

# -----------------------------------------------------------------------------
# AYARLAR VE YAPILANDIRMA
# -----------------------------------------------------------------------------
st.set_page_config(page_title="AI Data Analyst & Detective", layout="wide", page_icon="🕵️‍♀️")

# CSS ile biraz makyaj yapalım
st.markdown("""
<style>
    .main-header {font-size: 2.5rem; color: #4A90E2;}
    .sub-header {font-size: 1.5rem; color: #333;}
    .chart-desc {background-color: #f0f2f6; padding: 10px; border-radius: 5px; font-style: italic;}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# YARDIMCI FONKSİYONLAR
# -----------------------------------------------------------------------------

def get_gemini_response(image, api_key, prompt):
    # API Anahtarını yapılandır
    genai.configure(api_key=api_key)
    
    # Senin terminal çıktında KESİN VAR OLAN modelleri sırasıyla deneyecek liste
    models_to_try = [
        'models/gemini-flash-latest',  # 1. Deneme: En hızlı ve kotası bol olan
        'models/gemini-2.0-flash',     # 2. Deneme: Yeni model
        'models/gemini-1.5-pro-latest' # 3. Deneme: Güçlü model
    ]
    
    last_error = ""

    for model_name in models_to_try:
        try:
            # Modeli seç
            model = genai.GenerativeModel(model_name)
            
            # İsteği gönder (Prompt + Resim)
            response = model.generate_content([prompt, image])
            
            # Başarılı olursa döngüden çık ve cevabı döndür
            return f"✅ Başarılı! ({model_name} kullanıldı)\n\n" + response.text
            
        except Exception as e:
            # Hata alırsak (kota vs.) diğer modele geçmek için bekle
            print(f"⚠️ {model_name} hatası: {e}")
            last_error = str(e)
            time.sleep(1) # 1 saniye bekle
            continue
            
    # Hiçbiri çalışmazsa hatayı döndür
    return f"❌ Tüm modeller denendi ancak hata alındı. Lütfen 1-2 dakika bekleyip tekrar deneyin. Son hata: {last_error}"

def safe_plot(plot_func, *args, **kwargs):
    """Grafik çizim hatalarını yakalamak için sarmalayıcı fonksiyon."""
    try:
        st.plotly_chart(plot_func(*args, **kwargs), use_container_width=True)
    except Exception as e:
        st.warning(f"Bu grafik çizilemedi (Veri yapısı uygun olmayabilir): {e}")

# -----------------------------------------------------------------------------
# MODÜL 1: CSV ANALİZ VE GRAFİK ÇİZİMİ
# -----------------------------------------------------------------------------

def render_csv_analysis():
    st.markdown('<h1 class="main-header">📊 Veri Analizi (CSV)</h1>', unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Bir CSV dosyası yükleyin", type=["csv"])
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success("Dosya başarıyla yüklendi!")
            
            # Veri Önizleme
            with st.expander("Veri Önizleme ve İstatistikler", expanded=True):
                col1, col2 = st.columns(2)
                with col1:
                    st.dataframe(df.head())
                with col2:
                    st.write(df.describe())
            
            # Sütun tiplerini ayır
            num_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
            cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
            
            st.divider()
            st.markdown("### 📈 Otomatik Grafik Galerisi (10 Tür)")
            
            if not num_cols:
                st.error("Grafik çizmek için verinizde sayısal sütun bulunamadı.")
                return

            # Grafik Grid Yapısı
            chart_cols = st.columns(2)
            
            # 1. Scatter Plot
            with chart_cols[0]:
                st.subheader("1. Scatter Plot")
                if len(num_cols) >= 2:
                    fig = px.scatter(df, x=num_cols[0], y=num_cols[1], color=cat_cols[0] if cat_cols else None)
                    safe_plot(lambda: fig)
                    st.markdown('<p class="chart-desc">İki sayısal değişken arasındaki ilişkiyi gösterir.</p>', unsafe_allow_html=True)
                else:
                    st.info("Yeterli sayısal sütun yok.")

            # 2. Line Chart
            with chart_cols[1]:
                st.subheader("2. Line Chart")
                if len(num_cols) >= 1:
                    # Basitlik için index'i x ekseni kabul ediyoruz veya ilk sayısal sütunu kullanıyoruz
                    fig = px.line(df, y=num_cols[0], title=f"{num_cols[0]} Trendi")
                    safe_plot(lambda: fig)
                    st.markdown('<p class="chart-desc">Verinin eğilimini (genellikle zamanla) gösterir.</p>', unsafe_allow_html=True)

            # 3. Bar Chart
            with chart_cols[0]:
                st.subheader("3. Bar Chart")
                if cat_cols and num_cols:
                    fig = px.bar(df, x=cat_cols[0], y=num_cols[0], title=f"{cat_cols[0]} vs {num_cols[0]}")
                    safe_plot(lambda: fig)
                    st.markdown('<p class="chart-desc">Kategorik verilerin sayısal büyüklüklerini karşılaştırır.</p>', unsafe_allow_html=True)
                else:
                    st.info("Kategorik sütun eksik.")

            # 4. Box Plot
            with chart_cols[1]:
                st.subheader("4. Box Plot")
                if num_cols:
                    fig = px.box(df, y=num_cols[0], x=cat_cols[0] if cat_cols else None)
                    safe_plot(lambda: fig)
                    st.markdown('<p class="chart-desc">Verinin dağılımını, medyanını ve aykırı değerlerini gösterir.</p>', unsafe_allow_html=True)

            # 5. Violin Plot
            with chart_cols[0]:
                st.subheader("5. Violin Plot")
                if num_cols:
                    fig = px.violin(df, y=num_cols[0], box=True, points='all')
                    safe_plot(lambda: fig)
                    st.markdown('<p class="chart-desc">Box plot ve yoğunluk grafiğinin birleşimidir.</p>', unsafe_allow_html=True)

            # 6. Histogram
            with chart_cols[1]:
                st.subheader("6. Histogram")
                if num_cols:
                    fig = px.histogram(df, x=num_cols[0])
                    safe_plot(lambda: fig)
                    st.markdown('<p class="chart-desc">Tek bir değişkenin dağılım sıklığını gösterir.</p>', unsafe_allow_html=True)

            # 7. KDE / Density Heatmap (Plotly'de Density Contour)
            with chart_cols[0]:
                st.subheader("7. Density Heatmap")
                if len(num_cols) >= 2:
                    fig = px.density_heatmap(df, x=num_cols[0], y=num_cols[1])
                    safe_plot(lambda: fig)
                    st.markdown('<p class="chart-desc">Veri noktalarının yoğunluğunu renklerle ifade eder (2D KDE alternatifi).</p>', unsafe_allow_html=True)
                else:
                    st.info("Yeterli sayısal sütun yok.")

            # 8. Heatmap (Korelasyon)
            with chart_cols[1]:
                st.subheader("8. Correlation Heatmap")
                if len(num_cols) > 1:
                    corr = df[num_cols].corr()
                    fig = px.imshow(corr, text_auto=True, color_continuous_scale='RdBu_r')
                    safe_plot(lambda: fig)
                    st.markdown('<p class="chart-desc">Sayısal değişkenler arasındaki korelasyon matrisidir.</p>', unsafe_allow_html=True)
                else:
                    st.info("Korelasyon için en az 2 sayısal sütun gerekir.")

            # 9. Area Chart
            with chart_cols[0]:
                st.subheader("9. Area Chart")
                if len(num_cols) >= 2:
                    fig = px.area(df, x=num_cols[0], y=num_cols[1])
                    safe_plot(lambda: fig)
                    st.markdown('<p class="chart-desc">Çizgi grafiğin altı doldurulmuş halidir, hacmi vurgular.</p>', unsafe_allow_html=True)
                else:
                    st.info("Yeterli veri yok.")

            # 10. Donut Chart
            with chart_cols[1]:
                st.subheader("10. Donut Chart")
                if cat_cols:
                    # İlk kategorik sütunun değer sayımlarını al
                    pie_data = df[cat_cols[0]].value_counts().reset_index()
                    pie_data.columns = ['category', 'count']
                    fig = px.pie(pie_data, values='count', names='category', hole=0.4)
                    safe_plot(lambda: fig)
                    st.markdown('<p class="chart-desc">Parça-bütün ilişkisini gösteren halka grafik.</p>', unsafe_allow_html=True)
                else:
                    st.info("Kategorik veri yok.")

        except Exception as e:
            st.error(f"Dosya okunurken bir hata oluştu: {e}")

# -----------------------------------------------------------------------------
# MODÜL 2: GRAFİK DEDEKTİFİ (GEMINI VISION)
# -----------------------------------------------------------------------------

# MODÜL 2: GRAFİK DEDEKTİFİ (GEMINI VISION)
def render_graph_detective():
    st.markdown('<h1 class="main-header">🕵️‍♂️ Grafik Dedektifi (Gemini Vision)</h1>', unsafe_allow_html=True)
    st.markdown("Bir grafik resmi yükleyin, yapay zeka türünü bulsun ve R (ggplot2) kodunu yazsın!")

    # API Key Input
    api_key = st.sidebar.text_input("Google Gemini API Key", type="password", help="Google AI Studio'dan alabilirsiniz.")

    uploaded_image = st.file_uploader("Bir grafik resmi yükleyin (PNG/JPG)", type=["png", "jpg", "jpeg"])

    if uploaded_image is not None:
        image = Image.open(uploaded_image)
        st.image(image, caption='Yüklenen Grafik', use_column_width=True)

        if st.button("Dedektifi Çalıştır 🔍"):
            if not api_key:
                st.warning("Lütfen sol menüden Gemini API anahtarınızı girin.")
            else:
                # --- PROMPTU BURADA TANIMLIYORUZ ---
                system_instruction = """
                Sen kıdemli bir Veri Görselleştirme Uzmanısın ve R programlama dili (özellikle ggplot2 ve esquisse paketleri) konusunda otoritesin. Referans kaynağın 'data-to-viz.com' ve 'r-graph-gallery.com'.

                Görevlerin:
                1. Sana gönderilen grafik görselini analiz et.
                2. Bu grafiğin türünü tam olarak belirle (Örn: Ridgeline plot, Boxplot, Dendrogram vb.).
                3. Bu grafiğin hangi veri türleri için uygun olduğunu belirt.
                4. Bu grafiği R (ggplot2) ile oluşturmak için gerekli olan "Temsili Kodu" yaz. Kod, kullanıcı verisi olmasa bile çalışabilir 'dummy data' içermelidir.
                5. Eğer görsel estetikse (JAMA Network standartlarında), kullanılan renk paleti ve tema hakkında yorum yap.
                """
                # -----------------------------------

                with st.spinner("Gemini grafiği inceliyor..."):
                    try:
                        # DÜZELTİLEN KISIM: system_instruction'ı (promptu) 3. parametre olarak ekledik
                        result = get_gemini_response(image, api_key, system_instruction)
                        
                        st.markdown("### 🧠 Analiz Sonucu")
                        st.markdown(result)
                    except Exception as e:
                        st.error(f"Bir hata oluştu: {e}")

# -----------------------------------------------------------------------------
# ANA UYGULAMA
# -----------------------------------------------------------------------------

def main():
    # Sidebar
    st.sidebar.title("Navigasyon")
    st.sidebar.info("Bu uygulama Pandas, Plotly ve Google Gemini kullanılarak oluşturulmuştur.")
    


    # Sekmeler
    tab1, tab2 = st.tabs(["📂 Veri Analizi (CSV)", "👁️ Grafik Dedektifi"])

    with tab1:
        render_csv_analysis()
    
    with tab2:
        render_graph_detective()

if __name__ == "__main__":
    main()