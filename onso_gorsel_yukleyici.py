import os
import time
import traceback
import pyautogui
import keyboard
import pygetwindow as gw
import pyperclip
from collections import defaultdict

IMAGE_FOLDER = r"C:\Onso\Urun\Gorseller"
VALID_EXTENSIONS = ('.png', '.jpg', '.jpeg')

# EKRAN KOORDİNATLARI
SEARCH_BOX_COORDS = (490, 137)      # Arama kutusu
PRODUCT_LINK_COORDS = (105, 314)    # İlk ürünün mavi stok kodu linki
FILE_TAB_COORDS = (962, 207)        # Dosya sekmesi
ADD_FILE_BUTTON = (1100, 329)       # Dosya Ekle butonu
SAVE_BUTTON_COORDS = (1804, 666)    # Kaydet butonu
CLOSE_BUTTON_COORDS = (1500, 666)   # Kapat butonu

DELAY = 1.0

print("Otomasyon başlatılıyor...")

# Onso penceresini öne getir
try:
    onso_window = [w for w in gw.getAllTitles() if "onso" in w.lower()]
    if onso_window:
        win = gw.getWindowsWithTitle(onso_window[0])[0]
        win.restore() 
        win.activate() 
        print(f"'{onso_window[0]}' penceresi öne getirildi.")
except Exception as e:
    print(f"Pencere öne getirilemedi: {e}")

time.sleep(2)

# Görselleri barkodlarına göre gruplama tek ürüne çok görsel ise
grouped_images = defaultdict(list)

for filename in os.listdir(IMAGE_FOLDER):
    if filename.lower().endswith(VALID_EXTENSIONS):
        name_without_ext, ext = os.path.splitext(filename)
        barcode = name_without_ext.split("_")[0].strip() if "_" in name_without_ext else name_without_ext.strip()
        full_path = os.path.join(IMAGE_FOLDER, filename)
        grouped_images[barcode].append(full_path)

print(f"Toplam {len(grouped_images)} farklı ürün için görseller gruplandı.")
print("Otomasyon 5 saniye içinde başlıyor... Durdurmak için 'q' tuşuna basılı tutun.")
time.sleep(5)

for stock_code, image_list in grouped_images.items():
    if keyboard.is_pressed('q'):
        print("Otomasyon durduruldu.")
        break

    print(f"\n--- {stock_code} İşleniyor (Toplam {len(image_list)} Resim) ---")

    pyautogui.keyUp('ctrl')
    pyautogui.keyUp('shift')
    time.sleep(0.2)

    try:
        # 1. Arama kutusuna tıkla ve temizle
        pyautogui.click(SEARCH_BOX_COORDS)
        time.sleep(0.5)
        pyautogui.click(clicks=3)
        time.sleep(0.2)
        pyautogui.press('backspace')
        time.sleep(0.5)

        # 2. Barkodu yapıştır ve ara
        pyperclip.copy(stock_code)
        time.sleep(0.2)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.3)
        pyautogui.press('enter')
        time.sleep(DELAY * 2.5)

        # 3. Ürünü aç
        pyautogui.click(PRODUCT_LINK_COORDS)
        time.sleep(DELAY * 3.0)

        # 4. Dosya sekmesine geç
        pyautogui.click(FILE_TAB_COORDS)
        time.sleep(0.8)

        # 5. Ürüne ait tüm resimleri sırayla yükle
        for index, full_image_path in enumerate(image_list, start=1):
            print(f"[{index}/{len(image_list)}] Resim yükleniyor: {os.path.basename(full_image_path)}")
            pyautogui.click(ADD_FILE_BUTTON)
            time.sleep(DELAY * 1.5)

            pyperclip.copy(full_image_path)
            time.sleep(0.2)
            pyautogui.hotkey('ctrl', 'v')
            time.sleep(0.5)
            pyautogui.press('enter')
            time.sleep(DELAY * 3.0) 

        # 6. Kaydet ve Kapat
        pyautogui.click(SAVE_BUTTON_COORDS)
        time.sleep(DELAY * 2.5) 

        pyautogui.click(CLOSE_BUTTON_COORDS)
        time.sleep(DELAY * 1.5)

    except Exception as e:
        print(f"Hata oluştu ({stock_code}):")
        traceback.print_exc()
        time.sleep(2)
        continue

print("Tüm işlemler başarıyla tamamlandı!")
