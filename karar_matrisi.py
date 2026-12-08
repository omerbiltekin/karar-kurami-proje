import ast
import pandas as pd

# 1. Veri setini yükleme
df = pd.read_csv('data_jobs.csv')

# 2. description_tokens sütununu listeye çevir (alt çizgileri boşluğa normalize et: power_bi -> power bi)
def parse_skills(val):
    if pd.isna(val):
        return []
    try:
        return [s.strip().lower().replace('_', ' ') for s in ast.literal_eval(val)]
    except (ValueError, SyntaxError):
        return []

df['skills_list'] = df['description_tokens'].apply(parse_skills)
df = df[df['skills_list'].map(len) > 0].copy()

# Yardımcı sütunlar
df['skill_count'] = df['skills_list'].apply(len)
df['is_remote'] = df['work_from_home'].fillna(False).astype(bool)
df['is_full_time'] = df['schedule_type'].str.contains('Full-time', case=False, na=False)
df['is_senior'] = df['title'].str.contains(
    r'Senior|Sr\.|Sr |Lead|Principal|Manager', case=False, na=False
)

# 3. Alternatif teknik yeterlilikler (8 adet)
alternatifler = ['sql', 'python', 'excel', 'tableau', 'power bi', 'r', 'sas', 'aws']
toplam_ilan = len(df)

satirlar = []
for skill in alternatifler:
    alt_df = df[df['skills_list'].apply(lambda x: skill in x)]

    satirlar.append({
        'Yeterlilik': skill.upper(),
        'C1_Talep_Orani': round((len(alt_df) / toplam_ilan) * 100, 2),          # Fayda (Max)
        'C2_Medyan_Maas': round(alt_df['salary_standardized'].median(), 2),     # Fayda (Max)
        'C3_Remote_Orani': round(alt_df['is_remote'].mean() * 100, 2),          # Fayda (Max)
        'C4_Tam_Zamanli_Orani': round(alt_df['is_full_time'].mean() * 100, 2),  # Fayda (Max)
        'C5_Ek_Beceri_Sayisi': round(alt_df['skill_count'].mean(), 2),          # Maliyet (Min)
        'C6_Senior_Orani': round(alt_df['is_senior'].mean() * 100, 2),          # Maliyet (Min)
    })

karar_matrisi = pd.DataFrame(satirlar).set_index('Yeterlilik')

print("\n=== OLUŞTURULAN KARAR MATRİSİ ===")
print(karar_matrisi)

# Eksik veri kontrolü
if karar_matrisi.isna().any().any():
    print("\nUYARI: Matriste eksik (NaN) değer var! Alternatif listesini kontrol edin.")
else:
    karar_matrisi.to_csv('karar_matrisi.csv')
    print("\n'karar_matrisi.csv' başarıyla kaydedildi.")