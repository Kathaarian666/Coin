# `veri` dalının içeriği (31 Aralık 2026)

`veri` dalı araştırma verisinin arşividir (~3,7 GB). Tamamını çekme: kısmi klon için `PROJE.md` "Araştırma ortamını kurmak".
Dalın kendi `README.md` ve `arastirma/README.md` dosyaları sadece kök parquet'leri ve Ekim-Kasım klasörlerini anlatır; güncel liste burada.

## Kök
- `trades_<gün>.parquet`: Fomo'nun bütün Robinhood işlemleri, gün başına bir dosya, **1 Eylül – 10 Kasım** (zincirden indirildi; 3 Ekim – 10 Kasım
  11 Kasım'da yeniden indirildi). Kolonlar: block, ts, token, side (1 alım / 0 satış), trader, usd, amount.
- `supply.parquet`: coin arzları, coinin ilk Fomo alım bloğundaki değer (`fomo_supply.py`); `supply_keep.py` eski değeri hiç değiştirmez (`PROJE.md` §4.16h).
- `robinhood/<gün>/trades.csv.gz`: **3 Ekim'den bugüne**, botun gördüğü işlemler; sunucu her gece ~00:20 UTC gönderir (`VERI_GITHUB_TOKEN`).
  Bot kör kaldıysa eksik gün zincirden doldurulur (`robinhood_fill.py`; köke parquet koyma, `solana_import` son bloktan öncesini atlar).
  Araştırmada 11 Kasım'dan sonrası buradan okunur (`solana_import.py --chain robinhood`).
- `solana/` (pump.fun, 27 Ekim'e kadar) ve `bnb/`: bırakılan araştırmalar, artık büyümüyor.

## `arastirma/`
| Klasör | İçerik |
|---|---|
| `haftalik/` | **Perşembe sınavı** (`weekly_exam.sh`, `PROJE.md` §4.16c). `karne_<gün>.txt` her hafta eklenir (`karne_2026-12-17_duzeltilmis.txt` = 17 Aralık ölçüm düzeltmesi). Her hafta üzerine yazılanlar: `picks_top5.parquet` / `picks_top15.parquet` (seçimler), `events_top5.jsonl.gz` (zincir olayları), `pool_depth*.parquet` (derinlik + ücret), `lp_control_top15.parquet` (likidite kimde), `sellable_top5/15.parquet` (satış kontrolü), `picks_x5w` / `pool_depth_x5w` / `sellable_x5w.parquet` (aday model, 31 Aralık'tan, `PROJE.md` §4.16l), `bot_model.json` (botun modeli, bot `raw.githubusercontent.com`'dan kendisi indirir) |
| `zincir/` | Bütün Robinhood Uniswap V4 havuzları 1 Eylül – 21 Aralık (`v4_chain.py`, §4.16f): `havuz_<ay>.parquet` havuz başı özet, `fomo_ml_<ay>_<parça>.parquet` Fomo coinlerinin ham likidite olayları. Ayrıntı klasördeki `README.txt` |
| `2026-12-17/` | "Sonuçlar neden eksiye döndü" çalışması (§4.16e): betikler, adaylar, havuz türleri (`duzeltilmis_karne.py` ilk kaba hesaptır; geçerli olan `haftalik/karne_2026-12-17_duzeltilmis.txt`) |
| `2026-11-11/` | Aday yöntemler sınavının derinlik ölçümü (§4.16d) |
| `2026-11-10/` | İlk standart sınav (§4.16): `winners.parquet`, `picks_top5.parquet` (802 seçim), `events_top5.jsonl.gz`. Satış kontrolü yok |
| `2026-10-12/` | Ekim araştırması (5x'ten sonra satış, seçim payı; `events_3h` yarım). Ayrıntı `arastirma/README.md` |
| `bnb-geri/` | BNB geri dönük indirme (bırakıldı, §4.17) |

Proje dosyaları (`/mnt/project-files/`) ayrıdır: `dogrulama/` (22 Aralık bağımsız kontrol), `denetim/` (23 Aralık denetimi ve sonraki
testler: `etiket/` §4.16g, `tekrar/` §4.16h, `bot/` §4.16i, `onceleme/` §4.16j).
