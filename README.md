# Veri Analisti Teknik Yetkinliklerinin ÇKKV ile Değerlendirilmesi (`karar_kurami_proje`)

Bu depo, veri analisti pozisyonları için kritik teknik yetkinlikleri çok kriterli karar verme (ÇKKV) yöntemleriyle sıralamak amacıyla yürütülen grup projesinin kodlarını, veri/karar tablolarını ve görsel çıktılarını içerir.

## Proje Özeti ve Kapsam

* **Değerlendirilen Alternatifler (8 Yetkinlik):** SQL, Python, Excel, Tableau, Power BI, R, SAS ve AWS.
* **Kriterler (6 Kriter):** Talep (`C1_Talep`), Medyan Maaş (`C2_Medyan`), ... *(6 kriterin tam adlarını buraya netleştirip ekleyin)*.
* **Ağırlıklandırma Yöntemleri:** AHP, SWARA ve CRITIC.
* **Sıralama ve Uzlaşma Yöntemleri:** TOPSIS, COPRAS, VIKOR ve EDAS (toplam 12 ağırlık-yöntem kombinasyonu).
* **İleri Analizler:** Kombinasyonlar arası Spearman korelasyon analizi ve ağırlık duyarlılık analizi.

## Depo Yapısı

* `karar_matrisi.py` — Ham iş ilanı verisinden (`data_jobs.csv`) alternatif ve kriter bazlı karar matrisini (`karar_matrisi.csv`) oluşturan betik.
* `data_jobs.csv` — Kaggle kaynaklı iş ilanı veri seti.
* `karar_matrisi.csv` — Alternatiflerin kriter performans değerlerini içeren karar matrisi.
* `ckkv_analiz.py` — AHP, SWARA ve CRITIC ağırlıklarını hesaplayan; TOPSIS, COPRAS, VIKOR ve EDAS sıralamalarını, VIKOR kontrollerini, Spearman matrisini ve duyarlılık analizini üreten ana analiz betiği.
* `ckkv_sonuclar.xlsx` — Ağırlık tabloları, 12 kombinasyonun sıralama sonuçları ve özet çıktıları içeren Excel dosyası.
* `olusturulan_karar_matrisi.png` — Oluşturulan karar matrisinin görseli.
* `spearman_heatmap.png` — Yöntem/kombinasyon sıralamaları arasındaki Spearman korelasyon ısı haritası.
* `duyarlilik_analizi.png` — Kriter ağırlık değişimlerine göre sıralama duyarlılık grafiği.

## Ortam Kurulumu ve Çalıştırma

Proje sanal ortam (`.venv`) içinde `pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn` ve `openpyxl` paketleriyle çalıştırılmak üzere kurgulanmıştır:

```bash
# 1. Sanal ortamı oluştur ve etkinleştir
python3 -m venv .venv
source .venv/bin/activate

# 2. Gerekli kütüphaneleri yükle
pip install pandas numpy scipy matplotlib seaborn openpyxl

# 3. Karar matrisini üret ve ÇKKV analizini çalıştır
python karar_matrisi.py
python ckkv_analiz.py
```

> **Not:** `data_jobs.csv` dosyası boyut nedeniyle repoya eklenmezse (`.gitignore` üzerinden hariç tutulursa), ilgili dosyayı ortak paylaşılan klasörden `karar_kurami_proje/` dizinine yerleştirdikten sonra `karar_matrisi.py` çalıştırılmalıdır.

## Görev Paylaşımı ve Sonraki Adımlar

1. **Veri Hazırlama ve Karar Matrisi:** `data_jobs.csv` ön işleme adımlarının, metin/etiket çıkarma mantığının ve `karar_matrisi.csv` değerlerinin doğrulanması.
2. **Ağırlık ve ÇKKV Modelleme:** AHP, SWARA ve CRITIC ağırlık varsayımlarının ve TOPSIS, COPRAS, VIKOR, EDAS hesaplamalarının kontrolü.
3. **Korelasyon ve Duyarlılık Yorumu:** `spearman_heatmap.png` ve `duyarlilik_analizi.png` bulgularının (örneğin SQL'in üst sıralardaki konumu ve yöntemler arası tutarlılık) yorumlanması.
4. **Raporlama ve Sunum:** `ckkv_sonuclar.xlsx` tabloları ve `.png` görsellerinin ortak rapor/sunum dosyasına entegre edilmesi.
