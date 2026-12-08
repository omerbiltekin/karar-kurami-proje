# Veri Analisti Teknik Yetkinliklerinin ÇKKV ile Değerlendirilmesi (`karar-kurami-proje`)

Bu depo, veri analisti pozisyonları için kritik teknik yetkinlikleri çok kriterli karar verme (ÇKKV) yöntemleriyle sıralamak amacıyla yürütülen grup projesinin kodlarını, karar matrisi ve analiz çıktılarını ile görsellerini içerir.

## Proje Özeti ve Kapsam

* **Değerlendirilen Alternatifler (8 Yetkinlik):** SQL, Python, Excel, Tableau, Power BI, R, SAS ve AWS.
* **Kriterler (6 Kriter):** Talep (`C1_Talep_Orani`), Medyan Maaş (`C2_Medyan_Maas`), Uzaktan Çalışma (`C3_Remote_Orani`), Tam Zamanlılık (`C4_Tam_Zamanli_Orani`), Ek Beceri (`C5_Ek_Beceri_Sayisi`) ve Kıdem/Senior (`C6_Senior_Orani`).
* **Ağırlıklandırma Yöntemleri:** AHP, SWARA ve CRITIC.
* **Sıralama ve Uzlaşma Yöntemleri:** TOPSIS, COPRAS, VIKOR ve EDAS (12 ağırlık–yöntem kombinasyonu).
* **İleri Analizler:** Kombinasyonlar arası Spearman korelasyon analizi ve kriter ağırlık duyarlılık analizi.

## Depo Yapısı

* `karar_matrisi.py` — Ham iş ilanı veri setinden (`data_jobs.csv`) alternatif ve kriter performans değerlerini hesaplayarak karar matrisini (`karar_matrisi.csv`) üreten betik.
* `karar_matrisi.csv` — 8 teknik yetkinliğin 6 kriterdeki performans değerlerini içeren karar matrisi.
* `ckkv_analiz.py` — AHP, SWARA ve CRITIC ağırlıklarını hesaplayan; TOPSIS, COPRAS, VIKOR ve EDAS sıralamalarını, VIKOR koşullarını, Spearman korelasyonlarını ve duyarlılık analizini çalıştıran ana betik.
* `ckkv_sonuclar.xlsx` — Kriter ağırlıkları, 12 kombinasyonun sıralama sonuçları ve analiz tablolarını içeren Excel çalışma kitabı.
* `olusturulan_karar_matrisi.png` — Oluşturulan karar matrisinin görseli.
* `ckkv_analizleri.png` — ÇKKV analiz sonuçlarına ilişkin özet görsel.
* `spearman_heatmap.png` — Yöntem kombinasyonları arasındaki Spearman korelasyon ısı haritası.
* `duyarlilik_analizi.png` — Kriter ağırlık değişimlerine göre sıralama duyarlılık grafiği.
* `temel_cikarimlar.png` — Analizlerden elde edilen temel bulguların özet görseli.

## Ortam Kurulumu ve Çalıştırma

Proje sanal ortam (`.venv`) içinde `pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn` ve `openpyxl` paketleriyle çalıştırılmak üzere hazırlanmıştır:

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

> **Not:** Veri setini [Kaggle — Data Analyst Job Postings](https://www.kaggle.com/datasets/lukebarousse/data-analyst-job-postings-google-search/data) sayfasından indirip `data_jobs.csv` adıyla proje ana dizinine yerleştirdikten sonra `karar_matrisi.py` dosyasını çalıştırabilirsiniz.

## Görev Paylaşımı ve Sonraki Adımlar

1. **Veri Ön İşleme ve Karar Matrisi:** `data_jobs.csv` filtreleme/etiketleme mantığının ve `karar_matrisi.csv` değerlerinin doğrulanması.
2. **Ağırlık ve ÇKKV Modelleme:** AHP, SWARA ve CRITIC ağırlıklarının ve TOPSIS, COPRAS, VIKOR, EDAS sonuçlarının incelenmesi.
3. **Korelasyon ve Duyarlılık Yorumu:** `spearman_heatmap.png`, `duyarlilik_analizi.png` ve `temel_cikarimlar.png` çıktılarının rapor/sunum için yorumlanması.
4. **Raporlama ve Sunum:** `ckkv_sonuclar.xlsx` tabloları ve görsellerin ortak proje raporuna/sunumuna aktarılması.
