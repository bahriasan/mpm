# Tasarımlar

Taban (teorik anten) ve üç gerçek anten seçeneği. Hepsi TWT'li MPM ve 4 sabit anten. Varyantlarda anten yönleri
30° / 150° / 210° / 330° (burun ve kuyrukta aralık 60°, yanlarda 120°); taban K-05'teki ±45° / ±135°'de kalır.
Faz dizisi şimdilik kapsam dışı. (Kullanıcı kararları 2026-11-29.)

| Dosya | Anten ve polarizasyon | MPM çıkışı | Ek parça |
|---|---|---|---|
| `../MPM_Gereksinim_Agaci.xlsx` | **Taban**: teorik 9 dBi, 90° × 45°, polarizasyon kaybı yok | 150 W | — |
| `V1_QuadRidge_EgikTekPort.xlsx` | AS-48461-07 tek port (diğer port 50 Ω yükte), ±45° eğik montaj | 160 W | Yok — hazır parçalar |
| `V2_QuadRidge_Dairesel_Hibrit.xlsx` | Dairesel: iki port + 90° hibrit | 185 W | ≥ 250 W hibrit, **özel geliştirme** |
| `V3_QuadRidge_HV_Anahtar.xlsx` | H veya V, tehdide göre SPDT anahtarla seçilir | 120 W | Yüksek güçlü SPDT, **hazır ama sınırda** |
| `P_Pod_OnArka.xlsx` | **Pod**: burun ve kuyrukta 1'er AS-48461-07 (tek port, ±45° eğik), SPDT; algılama ve karıştırma yalnız ön/arka, RWR ikincil | 135 W | 270 VDC pylon → 28 VDC güç modülü, ram hava + fan, pod yapısı |
| `Anten_Trade.xlsx` | Tüm tasarımların karşılaştırması (ERP, kapsama, polarizasyon, MPM gücü, DC, ısı, kütle) + 127RH1 bilgi sütunu | | |

**Not — CAES/Frontgrade 127RH1** (7–18 GHz, 5–8 dBi, E 30° / H 60°, WRD650, 15 oz): geniş hüzmeli ama düşük kazançlı;
MALE'de ≈ 745 W MPM gerektirdiği için tasarım dışı bırakıldı. Jet entegrasyonunda daha geniş hüzme için aday olarak not edildi.
Güç taşıma ve frekansa göre kazanç yayımlanmamış (veri sayfası üyelik istiyor).
| `Arsiv/2026-11-29_CP_K15_calismasi.xlsx` | Dairesel polarizasyon + K-15 çalışması (taban dışı, referans) | | |

Her varyant dosyasının ilk sayfası (`Varyant`) parametreleri ve tabana göre tüm değişikliklerin günlüğünü içerir.
Varyantlara özgü açık kararlar `Acik_Kararlar` sayfasında `K-V1-xx`, `K-V2-xx`, `K-V3-xx`, `K-P-xx` koduyla.

## Üretim

```
py tools/varyantlar.py            # V1, V2, V3, P (seçmek için: py tools/varyantlar.py V2)
py tools/anten_trade.py           # Anten_Trade.xlsx
py tools/export_csv.py Tasarimlar/V1_QuadRidge_EgikTekPort.xlsx Tasarimlar/csv_V1   # diff için CSV
```

- `tools/anten_model.py`: ortak sayısal model (anten verisi, ERP, kapsama, MPM DC); karşılaştırma ve varyantlar aynı modeli kullanır.
- `tools/varyant_ortak.py`: tabanı yükleyip fark uygulayan kitaplık (zincir kontrolü kaydetmeden önce yapılır).
- `tools/varyantlar.py`: dört varyantın farkları (pod için `pod_donusumu`).

**Pod (P), kullanıcı kararı 2026-11-29:** aracı seviyesinde tek LRU, içinde LRM'ler (RWR, Jammer, MPM, SPDT, güç modülü,
soğutma). Kapsama ön/arka koni ±9° (6 GHz'te ≈ ±15°) — azimutun ≈ %11–18'i; yan tehditler karıştırılmaz. RF yolu 0,8 dB,
MPM 135 W / DC 560 W, sistem ≈ 870 W ve ≈ 34,9 kg (limit 30 kg, ≈ 4,9 kg aşım → K-P-02). Açık kararlar K-P-01…05.

## Çalışma kuralı

1. Varyant dosyaları elle düzenlenmez; ortak değişiklik yalnız tabanda yapılır.
2. Ardından `py tools/varyantlar.py` ve `py tools/anten_trade.py` yeniden çalıştırılır.
3. Varyanta özgü bir karar alınırsa `tools/varyantlar.py` içindeki ilgili bölüm güncellenir.
