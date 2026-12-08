import numpy as np
import pandas as pd
from scipy.stats import spearmanr
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================================================================
# 1. KARAR MATRİSİNİ YÜKLEME VE ÖLÇÜT YÖNLERİ
# ==============================================================================
df = pd.read_csv('karar_matrisi.csv', index_col='Yeterlilik')
alternatifler = df.index.tolist()
olcutler = df.columns.tolist()
X = df.values.astype(float)

# Ölçüt yönleri: 1 = Fayda (Max), -1 = Maliyet (Min)
yonler = np.array([1, 1, 1, 1, -1, -1])


# ==============================================================================
# 2. ÖLÇÜT AĞIRLIKLANDIRMA YÖNTEMLERİ (5 KARAR VERİCİLİ AHP, SWARA VE CRITIC)
# ==============================================================================

def hesapla_ahp(A):
    """Özvektör yöntemi ile AHP ağırlıkları ve Tutarlılık Oranı (CR)."""
    n = A.shape[0]
    RI_tablosu = {1: 0.0, 2: 0.0, 3: 0.58, 4: 0.90, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45}

    ozdegerler, ozvektorler = np.linalg.eig(A)
    max_idx = np.argmax(ozdegerler.real)
    lambda_max = ozdegerler[max_idx].real
    w = ozvektorler[:, max_idx].real
    w = w / np.sum(w)

    CI = (lambda_max - n) / (n - 1)
    CR = CI / RI_tablosu[n]
    return w, lambda_max, CI, CR


def hesapla_swara(sirali_olcutler, s_degerleri, tum_olcutler):
    """SWARA ağırlıklandırma yöntemi."""
    n = len(sirali_olcutler)
    k = np.ones(n)
    q = np.ones(n)

    for j in range(1, n):
        k[j] = 1 + s_degerleri[j]
        q[j] = q[j - 1] / k[j]

    w_sirali = q / np.sum(q)
    w_dict = dict(zip(sirali_olcutler, w_sirali))
    return np.array([w_dict[c] for c in tum_olcutler])


def hesapla_critic(X, yonler):
    """CRITIC nesnel ağırlıklandırma yöntemi."""
    m, n = X.shape
    R = np.zeros_like(X)

    for j in range(n):
        min_val, max_val = np.min(X[:, j]), np.max(X[:, j])
        if yonler[j] == 1:  # Fayda
            R[:, j] = (X[:, j] - min_val) / (max_val - min_val)
        else:               # Maliyet
            R[:, j] = (max_val - X[:, j]) / (max_val - min_val)

    std_j = np.std(R, axis=0, ddof=1)
    corr_mat = np.corrcoef(R, rowvar=False)
    C_j = std_j * np.sum(1 - corr_mat, axis=1)
    return C_j / np.sum(C_j)


# --- 5 Karar Vericinin AHP İkili Karşılaştırma Matrisleri (6x6) ---
# Sıra: [C1_Talep, C2_Maas, C3_Remote, C4_TamZamanli, C5_EkBeceri, C6_Senior]
ahp_kv_matrisleri = {
    'KV1': np.array([
        [1,    2,   4,   5,   3,   3],
        [1/2,  1,   2,   3,   2,   2],
        [1/4, 1/2,  1,   2,   1, 1/2],
        [1/5, 1/3, 1/2,  1, 1/2, 1/2],
        [1/3, 1/2,  1,   2,   1,   1],
        [1/3, 1/2,  2,   2,   1,   1],
    ], dtype=float),

    'KV2': np.array([
        [1,   1/2,  2,   4,   3,   3],
        [2,    1,   3,   5,   4,   4],
        [1/2, 1/3,  1,   3,   2,   2],
        [1/4, 1/5, 1/3,  1, 1/2, 1/2],
        [1/3, 1/4, 1/2,  2,   1,   1],
        [1/3, 1/4, 1/2,  2,   1,   1],
    ], dtype=float),

    'KV3': np.array([
        [1,    3,   4,   5,   2,   2],
        [1/3,  1,   2,   3,   1, 1/2],
        [1/4, 1/2,  1,   2, 1/2, 1/3],
        [1/5, 1/3, 1/2,  1, 1/3, 1/4],
        [1/2,  1,   2,   3,   1,   1],
        [1/2,  2,   3,   4,   1,   1],
    ], dtype=float),

    'KV4': np.array([
        [1,    2,   2,   5,   3,   4],
        [1/2,  1,   1,   4,   2,   3],
        [1/2,  1,   1,   3,   2,   2],
        [1/5, 1/4, 1/3,  1, 1/2, 1/2],
        [1/3, 1/2, 1/2,  2,   1,   1],
        [1/4, 1/3, 1/2,  2,   1,   1],
    ], dtype=float),

    'KV5': np.array([
        [1,    2,   4,   3,   4,   3],
        [1/2,  1,   3,   2,   3,   2],
        [1/4, 1/3,  1, 1/2,   1, 1/2],
        [1/3, 1/2,  2,   1,   2,   1],
        [1/4, 1/3,  1, 1/2,   1, 1/2],
        [1/3, 1/2,  2,   1,   2,   1],
    ], dtype=float),
}

print("=== BİREYSEL AHP TUTARLILIK KONTROLLERİ ===")
ahp_bireysel_agirliklar = {}
matris_carpimi = np.ones((6, 6), dtype=float)

for kv_ad, mat in ahp_kv_matrisleri.items():
    w_kv, l_kv, ci_kv, cr_kv = hesapla_ahp(mat)
    ahp_bireysel_agirliklar[f'AHP_{kv_ad}'] = w_kv
    matris_carpimi *= mat
    print(f"{kv_ad} -> Lambda_max: {l_kv:.4f} | CI: {ci_kv:.4f} | CR: {cr_kv:.4f} (< 0.10: {cr_kv < 0.10})")

# 5 Karar Vericinin Geometrik Ortalaması ile Grup AHP Matrisi
ahp_grup_matris = np.power(matris_carpimi, 1.0 / len(ahp_kv_matrisleri))
w_ahp, l_max, ci, cr = hesapla_ahp(ahp_grup_matris)
print(f"\nGRUP AHP -> Lambda_max: {l_max:.4f} | CI: {ci:.4f} | CR: {cr:.4f} (< 0.10 Tutarlı: {cr < 0.10})")


# --- 5 Karar Vericinin SWARA Değerlendirmeleri ---
swara_kv_verileri = {
    'KV1': (
        ['C1_Talep_Orani', 'C2_Medyan_Maas', 'C6_Senior_Orani', 'C5_Ek_Beceri_Sayisi', 'C3_Remote_Orani', 'C4_Tam_Zamanli_Orani'],
        [0.0, 0.25, 0.20, 0.15, 0.15, 0.20]
    ),
    'KV2': (
        ['C2_Medyan_Maas', 'C1_Talep_Orani', 'C3_Remote_Orani', 'C6_Senior_Orani', 'C5_Ek_Beceri_Sayisi', 'C4_Tam_Zamanli_Orani'],
        [0.0, 0.15, 0.25, 0.20, 0.10, 0.25]
    ),
    'KV3': (
        ['C1_Talep_Orani', 'C6_Senior_Orani', 'C5_Ek_Beceri_Sayisi', 'C2_Medyan_Maas', 'C3_Remote_Orani', 'C4_Tam_Zamanli_Orani'],
        [0.0, 0.20, 0.15, 0.15, 0.20, 0.20]
    ),
    'KV4': (
        ['C1_Talep_Orani', 'C2_Medyan_Maas', 'C3_Remote_Orani', 'C5_Ek_Beceri_Sayisi', 'C6_Senior_Orani', 'C4_Tam_Zamanli_Orani'],
        [0.0, 0.20, 0.15, 0.20, 0.10, 0.25]
    ),
    'KV5': (
        ['C1_Talep_Orani', 'C2_Medyan_Maas', 'C4_Tam_Zamanli_Orani', 'C6_Senior_Orani', 'C5_Ek_Beceri_Sayisi', 'C3_Remote_Orani'],
        [0.0, 0.25, 0.20, 0.15, 0.15, 0.15]
    ),
}

swara_bireysel_agirliklar = {}
for kv_ad, (sira, s_val) in swara_kv_verileri.items():
    swara_bireysel_agirliklar[f'SWARA_{kv_ad}'] = hesapla_swara(sira, s_val, olcutler)

# 5 Karar Vericinin Aritmetik Ortalaması ile Grup SWARA Ağırlıkları
w_swara = np.mean(list(swara_bireysel_agirliklar.values()), axis=0)

# --- CRITIC Nesnel Ağırlıkları ---
w_critic = hesapla_critic(X, yonler)

agirliklar_df = pd.DataFrame({
    'AHP': w_ahp,
    'SWARA': w_swara,
    'CRITIC': w_critic
}, index=olcutler)

kv_detay_df = pd.DataFrame({**ahp_bireysel_agirliklar, **swara_bireysel_agirliklar}, index=olcutler)
ahp_grup_matris_df = pd.DataFrame(ahp_grup_matris, index=olcutler, columns=olcutler)

print("\n=== NİHAİ ÖLÇÜT AĞIRLIKLARI (GRUP ORTALAMALARI + CRITIC) ===")
print(agirliklar_df.round(4))


# ==============================================================================
# 3. ALTERNATİF SIRALAMA YÖNTEMLERİ (TOPSIS, COPRAS, VIKOR, EDAS)
# ==============================================================================

def sirala_skor(skorlar, buyuk_iyi=True):
    s = pd.Series(skorlar)
    return s.rank(ascending=not buyuk_iyi, method='min').astype(int).values


def hesapla_topsis(X, w, yonler):
    norm = np.sqrt(np.sum(X**2, axis=0))
    V = (X / norm) * w

    ideal_pos = np.where(yonler == 1, np.max(V, axis=0), np.min(V, axis=0))
    ideal_neg = np.where(yonler == 1, np.min(V, axis=0), np.max(V, axis=0))

    S_pos = np.sqrt(np.sum((V - ideal_pos)**2, axis=1))
    S_neg = np.sqrt(np.sum((V - ideal_neg)**2, axis=1))
    C = S_neg / (S_pos + S_neg)
    return C, sirala_skor(C, buyuk_iyi=True)


def hesapla_copras(X, w, yonler):
    D = (X / np.sum(X, axis=0)) * w
    S_pos = np.sum(D[:, yonler == 1], axis=1)
    S_neg = np.sum(D[:, yonler == -1], axis=1)

    S_neg_sum = np.sum(S_neg)
    inv_S_neg_sum = np.sum(1.0 / S_neg)
    Q = S_pos + (S_neg_sum / (S_neg * inv_S_neg_sum))
    U = (Q / np.max(Q)) * 100
    return U, sirala_skor(U, buyuk_iyi=True)


def hesapla_vikor(X, w, yonler, v=0.5):
    f_best = np.where(yonler == 1, np.max(X, axis=0), np.min(X, axis=0))
    f_worst = np.where(yonler == 1, np.min(X, axis=0), np.max(X, axis=0))

    norm_fark = (f_best - X) / (f_best - f_worst)
    w_fark = norm_fark * w

    S = np.sum(w_fark, axis=1)
    R = np.max(w_fark, axis=1)

    S_best, S_worst = np.min(S), np.max(S)
    R_best, R_worst = np.min(R), np.max(R)

    Q = v * (S - S_best) / (S_worst - S_best) + (1 - v) * (R - R_best) / (R_worst - R_best)
    return Q, sirala_skor(Q, buyuk_iyi=False), S, R


def hesapla_edas(X, w, yonler):
    AV = np.mean(X, axis=0)
    PDA = np.zeros_like(X)
    NDA = np.zeros_like(X)

    for j in range(X.shape[1]):
        if yonler[j] == 1:
            PDA[:, j] = np.maximum(0, X[:, j] - AV[j]) / AV[j]
            NDA[:, j] = np.maximum(0, AV[j] - X[:, j]) / AV[j]
        else:
            PDA[:, j] = np.maximum(0, AV[j] - X[:, j]) / AV[j]
            NDA[:, j] = np.maximum(0, X[:, j] - AV[j]) / AV[j]

    SP = np.sum(PDA * w, axis=1)
    SN = np.sum(NDA * w, axis=1)

    NSP = SP / np.max(SP)
    NSN = 1 - (SN / np.max(SN))
    AS = 0.5 * (NSP + NSN)
    return AS, sirala_skor(AS, buyuk_iyi=True)


# ==============================================================================
# 4. 12 KOMBİNASYONUN ÇALIŞTIRILMASI
# ==============================================================================
agirlik_setleri = {'AHP': w_ahp, 'SWARA': w_swara, 'CRITIC': w_critic}
skorlar_dict = {}
siralamalar_dict = {}

print("\n=== VIKOR KOŞUL KONTROLLERİ ===")
for w_ad, w_vec in agirlik_setleri.items():
    c_top, r_top = hesapla_topsis(X, w_vec, yonler)
    skorlar_dict[f'{w_ad}-TOPSIS'] = c_top
    siralamalar_dict[f'{w_ad}-TOPSIS'] = r_top

    u_cop, r_cop = hesapla_copras(X, w_vec, yonler)
    skorlar_dict[f'{w_ad}-COPRAS'] = u_cop
    siralamalar_dict[f'{w_ad}-COPRAS'] = r_cop

    q_vik, r_vik, s_vik, r_max_vik = hesapla_vikor(X, w_vec, yonler, v=0.5)
    skorlar_dict[f'{w_ad}-VIKOR'] = q_vik
    siralamalar_dict[f'{w_ad}-VIKOR'] = r_vik

    sirali_idx = np.argsort(q_vik)
    dq = 1 / (len(alternatifler) - 1)
    avantaj = (q_vik[sirali_idx[1]] - q_vik[sirali_idx[0]]) >= dq
    istikrar = (sirali_idx[0] == np.argmin(s_vik)) or (sirali_idx[0] == np.argmin(r_max_vik))
    print(f"{w_ad}-VIKOR 1. Alternatif: {alternatifler[sirali_idx[0]]} | "
          f"Kabul Edilebilir Avantaj: {avantaj} | İstikrar: {istikrar}")

    as_edas, r_edas = hesapla_edas(X, w_vec, yonler)
    skorlar_dict[f'{w_ad}-EDAS'] = as_edas
    siralamalar_dict[f'{w_ad}-EDAS'] = r_edas

skorlar_df = pd.DataFrame(skorlar_dict, index=alternatifler)
siralamalar_df = pd.DataFrame(siralamalar_dict, index=alternatifler)

print("\n=== 12 KOMBİNASYON SIRALAMA TABLOSU (1 = En İyi) ===")
print(siralamalar_df)


# ==============================================================================
# 5. SPEARMAN SIRA KORELASYON ANALİZİ VE ISI HARİTASI
# ==============================================================================
yontem_adlari = siralamalar_df.columns.tolist()
n_yontem = len(yontem_adlari)

spearman_corr = pd.DataFrame(index=yontem_adlari, columns=yontem_adlari, dtype=float)
spearman_pval = pd.DataFrame(index=yontem_adlari, columns=yontem_adlari, dtype=float)

for i in range(n_yontem):
    for j in range(n_yontem):
        rho, pval = spearmanr(siralamalar_df.iloc[:, i], siralamalar_df.iloc[:, j])
        spearman_corr.iloc[i, j] = rho
        spearman_pval.iloc[i, j] = pval

plt.figure(figsize=(11, 9))
sns.heatmap(spearman_corr, annot=True, fmt='.2f', cmap='YlGnBu', vmin=0, vmax=1, square=True)
plt.title('12 ÇKKV Kombinasyonu Arası Spearman Sıra Korelasyonu')
plt.tight_layout()
plt.savefig('spearman_heatmap.png', dpi=300)
plt.close()


# ==============================================================================
# 6. DUYARLILIK ANALİZİ (CRITIC-TOPSIS Üzerinde 6 Senaryo)
# ==============================================================================
def normalize_w(w):
    return w / np.sum(w)

w_baz = w_critic.copy()
w_esit = np.ones(len(olcutler)) / len(olcutler)

w_degis = w_baz.copy()
idx_max, idx_min = np.argmax(w_baz), np.argmin(w_baz)
w_degis[idx_max], w_degis[idx_min] = w_degis[idx_min], w_degis[idx_max]

w_c1_art = w_baz.copy(); w_c1_art[0] *= 1.30; w_c1_art = normalize_w(w_c1_art)
w_c2_art = w_baz.copy(); w_c2_art[1] *= 1.30; w_c2_art = normalize_w(w_c2_art)
w_c6_art = w_baz.copy(); w_c6_art[5] *= 1.30; w_c6_art = normalize_w(w_c6_art)

senaryolar = {
    'S0_Baz(CRITIC)': w_baz,
    'S1_Esit_Agirlik': w_esit,
    'S2_MaxMin_Degis': w_degis,
    'S3_Talep_+30%': w_c1_art,
    'S4_Maas_+30%': w_c2_art,
    'S5_Senior_+30%': w_c6_art,
}

duyarlilik_siralamalar = {}
for s_ad, w_sen in senaryolar.items():
    _, r_sen = hesapla_topsis(X, w_sen, yonler)
    duyarlilik_siralamalar[s_ad] = r_sen

duyarlilik_df = pd.DataFrame(duyarlilik_siralamalar, index=alternatifler)
print("\n=== DUYARLILIK ANALİZİ SIRALAMALARI (TOPSIS) ===")
print(duyarlilik_df)

plt.figure(figsize=(10, 6))
for alt in alternatifler:
    plt.plot(duyarlilik_df.columns, duyarlilik_df.loc[alt], marker='o', linewidth=2, label=alt)
plt.gca().invert_yaxis()
plt.yticks(range(1, len(alternatifler) + 1))
plt.title('Duyarlılık Analizi: Ağırlık Senaryolarına Göre Sıralama Değişimi')
plt.ylabel('Sıralama (1 = En İyi)')
plt.xticks(rotation=20)
plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('duyarlilik_analizi.png', dpi=300)
plt.close()


# ==============================================================================
# 7. TÜM SONUÇLARI EXCEL'E AKTARMA
# ==============================================================================
with pd.ExcelWriter('ckkv_sonuclar.xlsx', engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name='Karar_Matrisi')
    ahp_grup_matris_df.to_excel(writer, sheet_name='AHP_Grup_Matrisi')
    kv_detay_df.to_excel(writer, sheet_name='KV_Bireysel_Agirliklar')
    agirliklar_df.to_excel(writer, sheet_name='Olcut_Agirliklari')
    skorlar_df.to_excel(writer, sheet_name='12_Kombinasyon_Skorlar')
    siralamalar_df.to_excel(writer, sheet_name='12_Kombinasyon_Siralama')
    spearman_corr.to_excel(writer, sheet_name='Spearman_Korelasyon')
    spearman_pval.to_excel(writer, sheet_name='Spearman_p_Degerleri')
    duyarlilik_df.to_excel(writer, sheet_name='Duyarlilik_Analizi')

print("\nTüm analizler tamamlandı ve 'ckkv_sonuclar.xlsx' güncellendi.")