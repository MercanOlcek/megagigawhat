# megagigahwat

**1 TB veriyi 100 Mbit/s hızla aktarmak ne kadar sürer?** Sabit hızda yaklaşık **22 saat 13 dakika 20 saniye**.

megagigahwat, indirme ve yükleme sürelerini tahmin eden bir Python ve Streamlit uygulamasıdır. Dracula temalı arayüzde veri boyutunu veya bağlantı hızını değiştirdiğinizde sonuç otomatik güncellenir. Uygulama dosya aktarmaz ve hız testi yapmaz.

## Vercel üzerinde yayınlama

1. ZIP içeriğini Git deponuza aktarın. Eski `app.py` ve `requirements.txt` dosyalarını güncelleyin.
2. Vercel projesinde Root Directory olarak `app.py` dosyasının bulunduğu klasörü seçin. Özel install, build ve output ayarlarını kaldırarak varsayılanları kullanın.
3. Deploy ile yayınlayın. Ana sayfada hızı 200 Mbit/s yapın. 1 TB için 11 saat 6 dakika 40 saniye görünmelidir.

Vercel sürümü Python standart kütüphanesini kullanır. `GET /sure?tb=1&mbit=100` isteği hesaplanan süreyi düz metin olarak döndürür. Her iki arayüz de `transfer.py` dosyasını kullanır.

## Yerel Streamlit kurulumu

Python 3.11 veya üzeri önerilir. ZIP arşivini çıkardıktan sonra terminali `app.py` ve `requirements.txt` dosyalarının bulunduğu klasörde açın.

### 1. Sanal ortam oluşturun ve etkinleştirin

**Windows · PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS ve Linux · Bash veya Zsh**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Bağımlılıkları kurun ve uygulamayı başlatın

```bash
python -m pip install -r requirements-streamlit.txt
python -m streamlit run app.py
```

Tarayıcı otomatik açılmazsa terminaldeki **Local URL** bağlantısını açın. Varsayılan adres [localhost:8501](http://localhost:8501) üzerinden erişilebilir. Sunucuyu durdurmak için terminalde **Ctrl+C** tuşlarına basın.

Sonraki çalıştırmalarda sanal ortamı etkinleştirip yalnızca `python -m streamlit run app.py` komutunu çalıştırmanız yeterli.

## Kullanım

1. **Veri boyutu (TB)** alanına aktarılacak toplam boyutu girin. Örneğin 250 GB için `0.25` yazın.
2. **Bağlantı hızı (Mbit/s)** alanına dosya indirirken indirme hızınızı, gönderirken yükleme hızınızı girin. Hızınız MB/s cinsindeyse değeri 8 ile çarpın.
3. Değeri yazdıktan sonra Enter tuşuna basın veya alanın dışına tıklayın. Tahmini süre gün, saat, dakika ve saniye olarak görünür.

| Veri boyutu | Bağlantı hızı | Tahmini süre |
|---|---:|---:|
| 250 GB (0,25 TB) | 100 Mbit/s | 5 saat 33 dakika 20 saniye |
| 1 TB | 100 Mbit/s | 22 saat 13 dakika 20 saniye |
| 1 TB | 1.000 Mbit/s | 2 saat 13 dakika 20 saniye |

## Hesaplama yöntemi

Uygulama ondalık birimleri kullanır. 1 TB, 1.000 GB veya 8.000.000 Mbit eder.

```text
Süre (saniye) = Veri boyutu (TB) × 8.000.000 / Bağlantı hızı (Mbit/s)
```

Sonuç en yakın tam saniyeye yuvarlanır. Hesaplama boyunca bağlantı hızının sabit kaldığı varsayılır. Ağ yoğunluğu, sunucu sınırları ve protokol ek yükü gerçek aktarım süresini uzatabilir.

## Python ile kullanım

Hesaplama fonksiyonunu Streamlit kurmadan başka bir Python dosyasından da çağırabilirsiniz.

```python
from transfer import transfer_suresi

print(transfer_suresi(tb=1, mbit=100))
# 0 gün 22 saat 13 dakika 20 saniye
```

Veri boyutu sıfır veya pozitif, hız ise sıfırdan büyük olmalıdır. Fonksiyon negatif boyut, geçersiz hız veya sonlu olmayan sayılar için `ValueError` üretir.

## Proje yapısı

| Dosya | Görevi |
|---|---|
| `app.py` | Vercel WSGI uygulaması ve yerel başlatıcı. |
| `calculator.html` | Vercel için web arayüzü. |
| `streamlit_ui.py` | Yerel Streamlit arayüzü. |
| `transfer.py` | Girdileri doğrular, süreyi hesaplar ve biçimlendirir. |
| `style.css` | Sonuç kartının görünümünü ve araç çubuğunun görünürlüğünü düzenler. |
| `.streamlit/config.toml` | Dracula renk paletini ve Streamlit ayarlarını tanımlar. |
| `requirements-streamlit.txt` | Desteklenen Streamlit sürüm aralığını belirtir. |
| `test_transfer.py` | Hesaplama ve girdi doğrulama testlerini içerir. |

## Testler

Proje klasöründe Python'un yerleşik test aracını çalıştırın.

```bash
python -m unittest -v
```

Testler örnek aktarım süresini, sıfır boyutu, tam gün dönüşümünü, saniye yuvarlamasını ve geçersiz girdileri kontrol eder.

## Sorun giderme

- **Streamlit bulunamıyor.** Sanal ortamı etkinleştirin ve aynı terminalde `python -m pip install -r requirements-streamlit.txt` komutunu tekrar çalıştırın.
- **Dracula teması görünmüyor.** Proje klasöründe gizli `.streamlit/config.toml` dosyasının bulunduğunu kontrol edin. Sunucuyu `app.py` dosyasının bulunduğu klasörden yeniden başlatın.
- **8501 bağlantı noktası kullanımda.** Uygulamayı `python -m streamlit run app.py --server.port 8502` komutuyla farklı bir bağlantı noktasında başlatın.
