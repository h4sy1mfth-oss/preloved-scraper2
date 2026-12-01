import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from database import init_db, simpan_data

def jalankan_scraping(target_url, jumlah_scroll=3):
    init_db()
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--start-maximized")
    # Hilangkan tanda '#' di bawah jika ingin berjalan di latar belakang tanpa membuka jendela browser
    # options.add_argument("--headless")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    hasil_scraping = []
    try:
        driver.get(target_url)
        time.sleep(5)  # Menunggu konten dinamis JavaScript termuat

        # Auto-scroll untuk memicu pemuatan item berikutnya
        for _ in range(jumlah_scroll):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)

        # SESUAIKAN selector CSS di bawah dengan struktur HTML halaman Preloved
        kartu_produk = driver.find_elements(By.CSS_SELECTOR, ".product-card, .item-card, article")

        for kartu in kartu_produk:
            try:
                nama = kartu.find_element(By.CSS_SELECTOR, "h2, h3, .product-title, .title").text.strip()
                harga = kartu.find_element(By.CSS_SELECTOR, ".price, .product-price").text.strip()
                
                try:
                    penjual = kartu.find_element(By.CSS_SELECTOR, ".seller, .username, .user-name").text.strip()
                except Exception:
                    penjual = "Penjual Preloved"

                try:
                    deskripsi = kartu.find_element(By.CSS_SELECTOR, "p, .description").text.strip()
                except Exception:
                    deskripsi = "-"

                url = kartu.find_element(By.TAG_NAME, "a").get_attribute("href")

                if nama and url:
                    hasil_scraping.append({
                        "nama_produk": nama,
                        "harga": harga,
                        "penjual": penjual,
                        "deskripsi": deskripsi,
                        "url": url
                    })
            except Exception:
                continue
    finally:
        driver.quit()

    data_baru = simpan_data(hasil_scraping)
    return len(hasil_scraping), data_baru
