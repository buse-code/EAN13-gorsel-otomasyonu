# EAN13-gorsel-otomasyonu

#  Onso B2B Otomatik Ürün Görseli Yükleyici

Bu Python otomasyonu, yerel bir klasörde stok kodlarına (barkodlara) göre isimlendirilmiş ürün görsellerini **Onso Cloud** B2B web arayüzüne otomatik olarak yüklemek için geliştirilmiştir.

##  Özellikler
* **Çoklu Görsel Desteği:** Aynı ürüne ait birden fazla görseli (`BARKOD_1.jpg`, `BARKOD_2.jpg` vb.) otomatik olarak gruplar, ürünü tek seferde açar ve tüm görselleri sırayla yükler.
* **Pano (Clipboard) Tabanlı Giriş:** Klavye tuşu takılmalarını (`Ctrl` kilitlenmeleri vb.) ve Türkçe karakter sorunlarını önlemek için metinleri `pyperclip` ile kopyala-yapıştır yöntemiyle aktarır.
* **Hata Toleransı:** Klasörde görseli olmayan ürünleri aramaz; aratıldığında sistemde bulunamayan barkodları ise akışı bozmadan pas geçer.
* **Acil Durdurma (Fail-Safe):** İşlem sırasında klavyeden `q` tuşuna basılı tutarak veya fareyi ekranın en sol üst köşesine sürükleyerek otomasyonu anında durdurabilirsiniz.
