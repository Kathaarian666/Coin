Robinhood Chain Uniswap V4: bütün havuzlar, 1 Eylül - 21 Aralık 2026 (scripts/v4_chain.py, PROJE.md §4.16f).
havuz_<ay>.parquet: o ay açılan her havuz için bir satır (açılış, coinler, ücret, hook, ilk likiditeyi ekleyen, ekleme/çekme
sayısı, en yüksek likidite, boşaltma = likidite zirvenin %10'una indiği ilk an, drain3h = aynısı sadece ilk 3 saate göre (sonraki bilgi yok); likidite V4'ün L biriminde, $ değil).
fomo_ml_<ay>_<parça>.parquet: Fomo'da 5+ alıcıya ulaşan coinlerin havuzlarındaki ham ModifyLiquidity olayları (likidite
değişimi 0 olmayanlar; işlem kimliği yok, blok + log sırası ile zincirden bulunur).
Bütün havuzların ham kayıtları (~2 GB parquet) saklanmadı: zincirden yeniden indirilebilir (`v4_chain.py fetch`).
