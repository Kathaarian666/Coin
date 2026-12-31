# Fomo Coin Tarayıcı — Proje Belgesi

Son güncelleme: 31 Aralık 2026 (31 Aralık karnesi; belgeler gözden geçirildi, uzun bölümler arşive taşındı; kaçırılan kazananlar, §4.16k; yeniden eğitim düzeltilmiş sınavla ve "5x + ağırlık" modeli karnede aday, §4.16l). Projenin güncel tek
özeti: amaç, durum, geçerli bulgular, açık işler. Eski ayrıntılar **`docs/ARSIV.md`**'de, aynı § numaralarıyla; yeni oturumda
okunması gerekmez. Hangi geçmiş sonucun geçerli olduğu **`DENETIM.md`**'de, `veri` dalının içeriği **`docs/VERI.md`**'de.

**Bu belgeyi kısa tut:** eskiyen durum ve haftalık notlar arşive taşınır, burada bir satırlık sonuç kalır. Biten iş §0'dan silinir,
sonucu ilgili bölüme yazılır (aynı oturumda; kullanıcının sunucuda yaptığı işler dahil).

## Yeni sohbete devir — yeni oturum ÖNCE BUNU okusun

### Projenin amacı (kullanıcı, 10 Kasım — eski hedeflerin yerine)
**"Amacım test yapmak: kârlı bir yöntem bulabilir miyiz. Bot, kurulum ve canlıya geçiş ikincil. Önce testte tatmin edici
sonuç, sonra canlı."** Gerçek parayla deneme önerilmez. 21-22 Aralık: kâr küçülen pazarla azalabilir; zarar tamamen önlenemiyorsa
en aza indirilsin (§4.16f). 28 Aralık'ta kullanıcı botun da karneyle aynı hale getirilip hazır tutulmasını istedi (§4.16i); bunun
dışında yeni bot özelliği yapılmaz.

### Test ölçütü (her yöntem bununla ölçülür: `scripts/scorecard.py`)
Haftalık kasa **$1.000**, işlem başı **$100**, alış gecikmesi **10 sn** (ileride otomatik işlem düşünülüyor; kullanıcının
tepki süresi etken değil), masraflar dahil, modelin görmediği haftalar. **Geçme: haftada en az +$500 net.** (Eski "haftada
kasa 2x" hedefi kalktı.) Yanında gösterilenler: en iyi işlem hariç kâr; kötümser koşul (`--depth-scale 0.5 --delay 30`).
Alışta satılamayan seçim alınmaz, sonradan satılamayan kısım 0 (`--sellable`, §6 kural 11).

### Nerede duruyoruz (31 Aralık)
- **Ana yöntem (kullanıcı, 11 Kasım):** 5. Fomo alıcısında 2x modelinin (10 tohumun ortalaması) en iyi %5'i, **sadece Pons dışı**
  coinler + **yan kural** (5x'te yarısını sat, kalanını 10 dk sonra; 5x gelmezse 3 saatte hepsini). Eski yöntem (hepsi, 5x'te sat) kıyas için.
- **Son sınav (31 Aralık):** 24 Aralık haftası **+$217, KALDI** (en iyi işlem hariç −$35; kârın hepsi tek coinden). 16 haftada
  **+$7.994, tam haftalar 3/16** (1, 8, 15 Eki); **29 Ekim'den beri 9 haftada −$294**, hiçbiri geçmedi. Tablo §4.16c.
- **Neden (§4.16e, `DENETIM.md`):** pazar küçüldü (satılabilen 5x coin haftada 538 → 1-8); 3 Aralık'tan beri V2 rug dalgası; model
  satılamayan coinlere yöneliyor (Pons dışı seçimlerin %21-75'i alışta satılamaz; sınav bunları almıyor).
- **Denetim (23 Aralık, `DENETIM.md`):** 22 Aralık'a kadarki bütün kâr rakamları şişikti (satılamayan coinler satılmış sayılıyordu;
  ana yöntemin yayınlanan kârının ~%80'i). Gerçek kâr sadece 24 Eyl – 28 Eki.
- **Denenip iyileştirmeyenler (Aralık):** stop-loss, ~300 giriş kuralı, para yönetimi (§4.16f); "2x ve
  satılabilir" etiketi (§4.16g); satılamayanları sıralamadan önce elemek (§4.16j). Model ve yöntem aynı.
- **Kaçırılan kazananlar (§4.16k, 31 Aralık):** 29 Ekim'den beri Fomo'da satılabilir 5x yapan 137 coinin 3'ü seçildi; 92'si 5. alıcıdan
  önce yükselmişti, kalanlar puan sıralamasına dağılmış. Kesimi gevşetmek bugünkü pazarda zararı büyütüyor (%5-15 dilimi −$3.131);
  sadece Pons'u geri almak kaybettirmiyor (karnenin kendi satırı, gürültü sınırında). Model sıralama gücünü satılamayan coinlere harcıyor.
- **Yeniden eğitim düzeltilmiş sınavla (§4.16l, 31 Aralık):** "3 saatte 5x etiketi + 14 gün yarı ömürlü ağırlık" modeli ana yöntemde
  16 haftada +$14.437, 7/16 (bugünkü +$7.994, 3/16), 29 Ekim'den +$1.210 (−$294); üç ayrı tohum grubunda aynı. Geriye bakarak, 4 varyantın
  en iyisi; en iyi işlem hariç 29 Ekim'den yine zarar. Kullanıcı 31 Aralık'ta karnede aday olarak izlenmesini seçti: 7 Ocak
  karnesinden "Aday model" bölümü (1. ileri hafta 31 Ara haftası). Bot ve karnenin ana modeli değişmedi; bota almak ayrı karar.
- **Adaylar (§4.16f):** 5 aday karnede ileri haftada izleniyor; 24 Ara haftası (1. hafta) hepsi +76 (kötümser +63). Bota alma ölçütü:
  24 Aralık'tan 4 ileri hafta, kötümser dahil hiç zarar haftası yok.
- **Tekrarlanabilirlik (§4.16h):** aynı veri aynı sonucu veriyor (3 hata düzeltildi); karnenin modeli 10 tohumun ortalaması (kullanıcı,
  28 Aralık). 31 Aralık karnesinin geçmiş haftaları bu yüzden 24 Aralık'takinden farklı.
- **Bot (§4.16i):** karnenin modeli ve ölçüsü bota taşındı (kullanıcı, 28 Aralık); adaylar ve frenler yazılı ama **kapalı** (`/yontem`),
  `/canli` kapalı. 29 Aralık'ta kuruldu, `/model` "10 tohumun ortalaması" (kullanıcı); 31 Aralık'ta üçüncü kontrat çifti için güncellendi.
  Model her Perşembe sınavından sonra kendiliğinden yenilenir: ilki 31 Aralık'ta yüklendi (29 Aralık
  akşamına kadarki veri). İlk `/karne` ve `/durum` zincirle ve karnenin betikleriyle aynı çıktı (31 Aralık, §4.16i).
- **⚠️ Fomo'nun üçüncü kontrat çifti (§0):** 30 Aralık ~22:00 UTC'den beri alımların ~yarısı. Kod ve sunucu 31 Aralık'ta düzeldi;
  30 Aralık dolduruldu, 31 Aralık'ın eksiği 1 Ocak'ta (o günlerin seçimleri 7 Ocak karnesinde değişebilir).
- **Gece veri gönderimi:** `VERI_GITHUB_TOKEN` 29 Aralık'ta yenilendi (kullanıcı; sunucuda `~/Coin/.env`); 30 ve 31 Aralık gönderimleri
  geldi. Yeni token'ın bitiş tarihi kayıtlı değil.
- **Haftalık görev:** Perşembe 08:53 İstanbul, `trig_01FWthyECauW2xYUgpiRz1u5` → `PUSH=1 bash scripts/weekly_exam.sh` → §4.16c
  tablosu ve bu bölüm güncellenir; aynı görev botun modelini `veri` dalına koyar (`bot_model.json`).

Açık işlerin tek listesi §0'dadır.

### Araştırma ortamını kurmak (yeni oturum)
- Hazır dosyalar (`docs/VERI.md`): `veri` dalı `arastirma/haftalik/` (son karnenin seçimleri `picks_top5.parquet` / `picks_top15.parquet`,
  zincir olayları `events_top5.jsonl.gz`, derinlik, satış ve likidite kontrolü; her Perşembe üzerine yazılır). Kısmi klon (dal 3,7 GB,
  tamamını çekme): `git fetch --depth 1 --filter=blob:none origin veri` + `git sparse-checkout set --no-cone '/arastirma/' '/*.parquet' '/robinhood/'`.
- İşlem veritabanı (`fomo.db`) depoda yok: parquet arşiv (`veri` kökü) **10 Kasım sonuna kadar tam**, sonrası `robinhood/<gün>/`
  (bot 10 Kasım'dan beri ikinci kontrat çiftini, 31 Aralık'tan beri üçüncüyü de görüyor, §0). En kolayı `bash scripts/weekly_exam.sh`
  (fomo.db'yi kurar: `data_import` + `solana_import --chain robinhood` + `fomo_supply` + `pons_launches`, ~8 dk; ardından sınavın
  tamamı). `winner_study.py` ~7 GB RAM ister.
- Karneyi yeniden üretmek: `python scripts/scorecard.py fomo.db picks_top5.parquet events_top5.jsonl.gz`
  (`--fetch` eksik olayları indirir; `--bank`, `--stake`, `--delay`, `--depth-scale`, `--top`, `--sellable`; tam komutlar `weekly_exam.sh`'ta).
- Venv: `numpy pandas pyarrow scikit-learn` + `requirements-dev.txt`. Testler: 167.

### Çalışma kuralları
`CLAUDE.md`'dedir. Ölçüm kuralları §6. Her yeni yöntem önce `scorecard.py` ile ölçülür, geçti/kaldı diye raporlanır.

## 0. Açık işler (kullanıcı kuralı, 3 Ekim: hiçbir iş atlanmaz)

Konuşulan bir iş bitmeden yeni işe geçilmez. "Şimdilik geç" denirse **ertelendi** olarak kalır ve uygun anda hatırlatılır. Biten
işin satırı silinir, sonucu ilgili bölüme yazılır. Kodda geçen eski numaralar (A1-A10, B1-B8, D1-D12) `docs/ARSIV.md` §0'dadır.

| İş | Durum |
|---|---|
| **Fomo'nun üçüncü kontrat çifti (31 Aralık'ta bulundu):** entry `0x6c25a7852f18089e111f155902075dd2ef48a9c8`, executor `0xf07fdbfe5bef606287f24f24a47d4e55a246a1ec`; aynı olay, aynı ayaklar. 30 Aralık ~22:00 UTC'den beri **alımların ~yarısı** burada, satış yok (satışlar eski çiftte). Kod düzeldi (31 Aralık, kullanıcı "ok"): `fomo.py` + `fomo_download.py`, gerçek veride 418 / 418 işlem doğru okundu. Sunucu 31 Aralık'ta güncellendi (kullanıcı). 30 Aralık'ın eksiği dolduruldu (329 alım; dosyadaki 5.728 kaydın hepsi zincirde de var; `robinhood_fill.py`). **Kalan:** (1) 31 Aralık'ın kurulumdan önceki eksiği: 1 Ocak'taki gece gönderiminden sonra `robinhood_fill.py <veri> 2026-12-31` + `veri` dalına push, 7 Ocak sınavından önce (köke parquet **koyma**: `solana_import` son bloktan öncesini atlar); (2) `sell_check.py` / `exam.py` transfer testi yeni executor'ı denemiyor (satışlar eski çiftte olduğu için şimdilik doğru) | **1 Ocak'ta bitirilecek** |
| Haftada +$500 hedefi bu küçülen pazarda gerçekçi mi (§4.16e) | **kullanıcıyla konuşulacak** |
| Aday "Pons dışı + sadece V4 + en iyi %15" (§4.16f): 24 Aralık'tan 4 ileri hafta, kötümser dahil hiç zarar haftası yoksa bota alınması önerilir. Not: hedef 22 Aralık'ta "zararı en aza indir" oldu (§4.16f); bu ölçüt değişsin mi konuşulmadı | izleniyor: 1. hafta zararsız (+76, kötümser +63) |
| Aday 2 ("kontratın kendisi" likiditeli coinlere $25), aday 2 + pazar freni, aday 2 + iki fren ve aday 3 (bu coinler alınmaz), §4.16f: aynı ölçütle | izleniyor: 1. hafta hepsi +76 (kötümser +63; frenler basmadı) |
| "V2'siz" aday kuralı (`scorecard.py --no-v2`): ileri haftalarda izle; bota eklemek ayrı karar (düzeltilmiş: 29 Eki'den beri −167, ana −910) | izleniyor: 24 Ara haftası +217 |
| Depo herkese açık (sunucu IP'si ve strateji içinde): gizli yapılsın mı. Gizli olursa sunucunun güncelleme ve veri gönderimi için token ayarı gerekir; botun haftalık model indirmesi de (`config.py` `MODEL_URL`, token'sız `raw.githubusercontent.com`) çalışmaz | kullanıcı kararı bekliyor |
| Seçim payı %10 (§4.11, §4.16d: kararlı değil). §4.16k: Eyl-Eki'de %5-10 dilimi iyiydi, 29 Eki'den beri %5-15 dilimi −$3.131 (80 işlemde 2 5x) | ertelendi |
| §4.16l: "5x etiketi + 14 gün ağırlık" modeli karnede aday (kullanıcı, 31 Aralık; geriye bakarak ana yöntem 16 haftada +$14.437, 7/16 ↔ +$7.994, 3/16; 29 Eki'den +$1.210 ↔ −$294). Karnenin "Aday model" bölümü; bota almak ayrı karar, ölçütü konuşulmadı | izleniyor: 1. hafta 31 Ara (7 Ocak karnesi) |
| §4.16k önerisi: Pons seçimleri yan kuralla geri alınsın mı (karne: bütün seçimler + yan kural 16 haftada +$11.452, 5/16 ↔ ana +$7.994, 3/16; 29 Eki'den +$96 ↔ −$294; fark gürültü sınırında) | kullanıcıya soruldu (31 Aralık) |
| A7: Base zinciri | ertelendi |

## 1. Amaç ve geçerli kararlar

Öncelik kârlı yöntemi testle bulmak (yukarıda). Botun tanımı: Fomo'da (Robinhood Chain) yeni coinlerden yükselme ihtimali en
yüksekleri bulur, satılamayanları eler, kalanı raporlar. **Alım-satım kararı kullanıcınındır; bot işlem yapmaz.**

| Konu | Karar |
|---|---|
| Rapor | **Güven puanı** + **2x ihtimali** (en çok etkileyen nedenlerle) + bildirim fiyatı |
| Seçim ölçüsü | Coin bildirim fiyatının brüt 2x'ine ulaşır; süre sınırı yok |
| Bildirimden sonra | Yan kural: 5x'te "yarısını sat", 10 dk sonra "kalanını sat", 3 saatte 5x yoksa "süre doldu" |
| Güvenlik — eleme | **Sadece satılamama:** honeypot ya da toplam vergi **≥ %10**. Doğrulanamazsa elenmez, "⚠️ satılabilirlik doğrulanamadı" yazar |
| Güvenlik — rapor | Diğer 14 kontrol eleme yapmaz, raporda görünür; 0-100 güven puanı geçmişteki tuzak oranına göre |
| "Tuzak" | **Satılamayan** ya da **rug** (likidite çekildi / 2x görmeden kısa sürede %90+ çöktü) |
| Kaynak | Sadece ücretsiz (X/Twitter API yok); Fomo "thesis" yazıları kullanılmaz; karar gerçek Fomo zincir verisiyle, DexScreener tahmini ölçü olmaz |
| Evren | Sadece Fomo'da yayınlanan Robinhood Chain coinleri |

## 2. Plan

Eski adımlar (temizlik, güvenlik, yükseliş kriterleri, simülasyon, bot, canlı izleme, diğer zincirler) `docs/ARSIV.md` §2'de.
10 Kasım'dan beri sıra: **test → tatmin edici sonuç → ancak sonra canlı.** Her adım sonunda kullanıcıyla durulur.

## 3. Botun şu anki hali

- 5. Fomo alıcısına ulaşan her yeni coin 20 kriterle puanlanır; önceki 2 günün puanlarına göre en iyi %5 (Pons dışında %15'e kadar,
  adaylar için) seçim olur. Para harcanmaz. Pons seçimleri izlenir ama bildirilmez.
- Model karneninki (10 tohum): depoda `paper_model.json` (27 Aralık'a kadarki veri), yenisi her Perşembe `veri` dalından kendiliğinden
  yüklenir (`model_update.py`, 6 saatte bir bakar; `/canli` açıkken sorar). İlk yenisi 31 Aralık'ta kondu (29 Aralık akşamına kadarki veri). Holder modeli (`paper_model_h.json`) 4 Kasım'da kaldı, sadece kıyas.
- `/karne`: Perşembe karnesinin ölçüsüyle bütün yöntemler, normal + kötümser (`picks.py`, `exam.py`, §4.16i); geçmişi kurulum
  gününden başlar. Eski şişik ölçü `/karne eskiolcu`. `/yontem`: gerçek bildirimin yöntemi (varsayılan ana). `/canli` kapalı.
- Fomo'nun üç kontrat çiftini okur (`fomo.py` `FOMO_CONTRACTS`; üçüncüsü 30 Aralık'tan, §0). Gördüğü işlemleri her gece `veri` dalına gönderir.
- Kör bot alarmı (`watchdog.py`): 30 dk işlem yoksa ya da işlem sayısı birden düşerse Telegram'a yazar.
- pump.fun ve BNB toplayıcıları kapalı. Ayrıntı ve eski sürümler: `docs/ARSIV.md` §3.

## 4. Bulgular

Her satır bölümün sonucudur; ayrıntı `docs/ARSIV.md`'de aynı numarayla. Aşağıda kısa metni duranlar: §4.16c, §4.16e-§4.16l
(tam metinleri arşivde, "tam metin, 31 Aralık").
**Denetim sütunu (23 Aralık, `DENETIM.md` §3):** "şişik" = satılamayan coinler satılmış sayılarak ölçüldü (22 Aralık öncesi bütün kâr
rakamları); "geçerli" = bu hatadan etkilenmiyor ya da düzeltilmiş ölçümle aynı sonuç.

| § | Konu | Sonuç | Denetim |
|---|---|---|---|
| 4 (giriş) | İlk araştırma (17-28 Eylül) | Fiyat ölçüsü sonradan hatalı bulundu; sadece yön gösterir | — |
| 4.1 | Güvenlik ölçümü | 7.714 coinde tuzak %3,6; Pons değilse %7,6, Pons ise %1,8 | Geçerli; seçimleri anlatmıyor (seçimlerde satılamaz %21-75) |
| 4.2 | Yükseliş ölçümü | 2x'e medyan 17 dk; hızlı, büyük alımlı ve genç coin daha iyi | Büyük ölçüde geçerli |
| 4.3 | Geniş veri (10 Eyl – 1 Eki) | En iyi %2'de 2x %55; pazar o zamandan soğuyor | Şişik |
| 4.4 | Farklı açılar | Bildirim anı 5. alıcı ve 20 kriter buradan | — |
| 4.4b | Çıkış kuralları taraması | Sessizleşmiş coini son Fomo fiyatından satma varsayımı **sahte kâr** üretiyordu | Geçerli |
| 4.4c | Gerçek çıkış değeri | Seçimlerin ~%20'sinde likidite çekilmiş; en iyi kural 5x'te hepsini satmak | Kural sırası geçerli, kasa çarpanları şişik |
| 4.5, 4.5b | Solana, BNB, Base fizibilitesi | Teknik olarak okunabiliyor; Base ertelendi | Geçerli |
| 4.5c-4.5e | pump.fun | **Kârsız, bırakıldı (10 Kasım):** 11 günlük ileri testte 105 işlem, işlem başı 1,002x | Karar geçerli |
| 4.6 | Taze gün testi, holder kriterleri | 2x oranı araştırmayla tutarlı (11 seçim, küçük örnek) | Şişik |
| 4.7 | Kâğıt test (3-8 Ekim) | Karne sınavla tutarlı; eski satış kuralı zararda | Şişik (ikisinde de satış kontrolü yok) |
| 4.8 | Riskli seçimleri elemek | 5x kuralında zararlıydı (kasa 3,12x → 1,65-1,77x/hafta); V2 rug dalgasından önceki veri | **Geçersiz yorum:** düşen kâr çoğunlukla satılamayan coinlerin sahte kârı |
| 4.9 | Tüm-pazar kriterleri | Belirgin iyileşme yok, kapatıldı | Karar geçerli |
| 4.10 | 5x'ten sonra satış | 10 dk tutmak Eylül'de belirgin, Ekim'de az iyi → yan kural | Geçerli (düzeltilmiş: yan +8.788 ↔ 5x'te hepsi +6.059) |
| 4.11 | Hız ve seçim payı | 5x'i Fomo'dan izlemek yeterli (fark ~1 sn); %10 payı yarım kaldı | Geçerli |
| 4.12-4.15 | Haftalık sınav + eğitim (15 Eki – 5 Kas) | Holder modeli beş haftada ana modeli geçmedi; Fomo 26 Ekim'de kontrat değiştirdi (§4.14) | Kasa çarpanları şişik |
| 4.16 | Standart sınavın ilk karnesi | Eski yöntem 8 tam haftanın 7'sini geçti; kâr pazarla küçülüyor | Şişik: düzeltilmiş eski yöntem 6/14 |
| 4.16b | Zincirden derinlik ve ücret | Gerçek derinlik tahminin 3,75 katı; sonuç yine 7/8 | Derinlik/ücret geçerli, karne şişik |
| 4.16d | Aday yöntemler | Pons dışı + yan kural 7/8, kötümserde de 7/8 → ana yöntem; 15 dk riskli kuralı zararlı; %10 pay kararsız | **Pons dışı dayanağı zayıfladı:** işlem başı +$63 ↔ +$22 iken düzeltilmiş +$23 ↔ +$19 (5x kuralı) |
| 4.17 | BNB | Gerçek derinlikle kendi modeli 1/2 hafta, Robinhood modeli 0/3 → **bırakıldı (11 Kasım)** | Karar geçerli |

### 4.16c Haftalık sınav (11 Kasım'dan; 24 Aralık'tan satış kontrollü)

Her Perşembe görev `PUSH=1 bash scripts/weekly_exam.sh` çalıştırır (~1 saat; zincir RPC'si, ~7 GB RAM): `veri` dalından fomo.db →
veri sağlığı (son 14 günün günlük işlem sayısı; birden düşüş = bot kör) → `winner_study` (3 Eylül'den) → `profit_study` (10 Eylül'den
walk-forward, 5. alıcı, 2x modeli = 10 tohumun ortalaması, en iyi %5) → `scorecard --fetch` → `pool_depth` → `lp_control` → `v4_chain`
→ `sell_check` (V4 botun satış simülasyonuyla, V2/V3/havuzu bilinmeyen transfer testiyle; Pons kontrol edilmez) → karne (ölçülen
derinlik + havuz ücreti, V4 taban %1,48; kötümser: derinlik ×0,5, 30 sn). Aday model (§4.16l): `profit_study`'nin `x5w` modeli aynı
koşuda eğitilir, Pons dışı en iyi %5'i ana karnenin zincir ölçümlerini yeniden kullanarak ölçülür ("Aday model" bölümü).
Çıktılar `veri` dalı `arastirma/haftalik/` (`docs/VERI.md`).
Hafta sınırları ilk seçimden (10 Eylül 00:17 UTC) 7'şer gün.

Ana yöntem tablosu **31 Aralık karnesinden** (10 tohumlu model, satış kontrolü, çıkış havuzdan, kasalı). Yeni model ve tekrarlanabilirlik
düzeltmeleri geçmiş haftaları da değiştirdi (§4.16h); 23 Aralık denetiminin tek tohumlu tablosu ve satış kontrolsüz "yayınlanan" rakamlar
`DENETIM.md` §2'de. Tam haftalar **ana 3/16 · kötümser 3/16 · eski yöntem 5/16**.

| Hafta | Pons dışı seçim (alışta satılamaz) | **Ana: Pons dışı + yan** (en iyi hariç) | Ana kötümser | Eski yöntem (hepsi, 5x) | Sonuç (ana) |
|---|---|---|---|---|---|
| 10 Eyl | 76 (12) | −940¹ (−1.001) | −987 | −956¹ | kaldı |
| 17 Eyl | 57 (20) | −552 (−929) | −927 | −908 | kaldı |
| 24 Eyl | 42 (5) | +347 (−40) | +194 | +3.653 | kaldı |
| 1 Eki | 33 (0) | +3.166 (+2.476) | +2.829 | +3.433 | geçti |
| 8 Eki | 32 (1) | +4.089 (+3.531) | +3.668 | +2.400 | geçti |
| 15 Eki | 39 (13) | +1.763 (+943) | +1.323 | +944 | geçti |
| 22 Eki | 15 (6) | +415 (+117) | +402 | +181 | kaldı |
| 29 Eki | 15 (12) | −134 (−132) | −144 | −277 | kaldı |
| 5 Kas | 9 (5) | +41 (−166) | −54 | +28 | kaldı |
| 12 Kas | 7 (6) | −64 (0) | −67 | −230 | kaldı |
| 19 Kas | 10 (9) | −48 (0) | −41 | +645 | kaldı |
| 26 Kas | 11 (9) | +135 (−47) | +123 | +438 | kaldı |
| 3 Ara | 8 (5) | −284 (−196) | −292 | −284 | kaldı |
| 10 Ara | 11 (4) | −455 (−519) | −482 | −548 | kaldı |
| 17 Ara | 9 (4) | +298 (−173) | +179 | 0 | kaldı |
| 24 Ara | 6 (3) | **+217 (−35)** | +198 | +215 | **kaldı** |
| **16 hafta** | 380 (114) | **+7.994 (+3.829)**; 29 Eki'den −294 | +5.922 | +8.734 | 3/16 |

¹ Kasa ilk günlerin kayıplarıyla bitiyor (10 Eyl: 64 alınabilir seçimin 15'inde işlem); sınırsız kasayla ana −1.957, eski yöntem +2.428.

**Eğilim (31 Aralık):** son 4 hafta −284 / −455 / +298 / +217 = −$224, dördü de kaldı; son iki haftanın artısı tek coine bağlı (o işlem
hariç −173 ve −35). 31 Aralık'ta başlayan hafta 7 Ocak karnesinde.
**Adaylar,** 24 Ara haftası (4 haftalık ölçütün 1. haftası): aday 1-5 hepsi +76, kötümser +63 (4 işlem, frenler basmadı); V2'siz +217.
Aday model (§4.16l) 7 Ocak karnesinden (1. ileri hafta 31 Ara).
**Veri sağlığı:** DÜŞÜK işaretli gün yok; Fomo işlemi 25 Aralık'tan beri yarıya indi (günde ~10-12 bin → 5,4-6,5 bin; 29-30 Aralık'ta
başka kontrat yok, düşüş gerçek). Üçüncü kontrat çifti 30 Aralık akşamı başladı (§0).

### 4.16e Sonuçlar neden eksiye döndü (17 Aralık, kullanıcı sordu)
- **Pazar (ana neden):** yeni coinlere Fomo alımı haftada $186M → $0,6M; 3 saatte 5x yapan coin haftada 551 → 6. Kâr birkaç 5x'ten
  geliyor, 5x gelmezse zarar kaçınılmaz. Denetim: satılabilen 5x'ler de aynı oranda düştü (538 → 1-8).
- **V2 rug dalgası (3 Aralık'tan):** Pons dışı adaylarda Uniswap V2 havuzlu coin haftada 1-3'ten 92'ye çıktı; 10 Ara haftasında %96'sının
  havuzu 3 saatte boşaltıldı (medyan 29 dk). V2/V3 seçimlerinin hepsi satılabilir: zarar gerçek rug.
- **Model:** sıralama gücü duruyor (2x AUC 0,6-0,8) ama ihtimaller fazla iyimser (seçimlere ~%50 2x diyor, gerçekleşen %25-44);
  eğitim verisi Eylül ağırlıklı.
- **İki ölçüm düzeltmesi (17 Aralık, kullanıcı "ok"):** değerleme coinin ana havuzundan (yan havuzdaki tek işlem pozisyonu sıfırlıyordu);
  Uniswap V2/V3 havuzları okunuyor (`exit_truth.find_v23`). Geçti/kaldı hiçbir haftada değişmedi.
- **"V2'siz" aday** (`scorecard.py --no-v2`): zararı azaltıyor, kâra çevirmiyor (düzeltilmiş: 29 Eki'den −167, ana −910); karnede izleniyor.
  Betikler `veri` dalı `arastirma/2026-12-17/`.

### 4.16f Zarara dönmeyen seçim arayışı (21-22 Aralık, kullanıcı: "kâr azalabilir ama zarara dönmemeli")
Bütün kurallar **geriye bakarak** bulundu (~300 kural, 20 fren ayarı) → ileri haftada sınanmadan bota girmez. Düzeltme öncesi
rakamlar şişik; tam metin arşivde.
- **Karnedeki adaylar** (hepsi Pons dışı + sadece V4 havuzlu + en iyi %15, yan kural; `--only-v4 --anchor-from picks_top5.parquet`):
  aday 1 = bu kadar; aday 2 = likiditeyi coin kontratının kendisi eklediyse $25 (`lp_control.py`, `--ctrl-stake self=25`); aday 3 =
  bu coinler alınmaz (`self=0`); aday 4 = aday 2 + pazar freni (`--brake 20,0.4`: son satılan 20 seçimin %40'ı stake'in %80+'ını
  kaybettiyse yeni alış yok); aday 5 = aday 4 + zincir geneli fren (`--market-rug ... --market-rug-max 0.4`: son 24 saatte likidite
  alan V4 havuzlarının %40'ı ilk 3 saatte boşaltıldıysa yeni alış yok; bütün V4 havuzları `veri` dalı `arastirma/zincir/`).
- **Düzeltilmiş sonuç (22 Aralık akşam, bağımsız kontrol `/mnt/project-files/dogrulama/`):** hiçbir adayda 14 hafta zararsız değil;
  Kas-Ara kârı ~$0-400, 17-21 Aralık hepsi −241. Aday 2'nin bütün avantajı satılamayan coinlerdendi.
- **Nitel bulgular (düzeltmeden etkilenmeyen):** likiditeyi launchpad hook'u / launchpad kontratı tutan coinlerde rug ≈ %0; "kontratın
  kendisi" likiditeli coinler Eylül'ün görünen kazancıydı, Kas-Ara'da hepsi satılamaz. Kas-Ara zararlarının çoğu alıştan ~10 dk sonra
  uyarısız boşaltma (stop-loss yakalayamaz); geliştirici cüzdanı, kontrat kodu, derinlik eşiği, erken çıkış, geç giriş ayırmıyor. Fomo
  verisinden piyasa geneli rug oranı ölçülemiyor. Fren alınmayan seçimleri kâğıt üzerinde izlemeli, yoksa bir kez basınca açılmıyor.
- **Karar (kullanıcı, 22 Aralık, "her ikisi"):** (a) adaylar karnede; **bota alma ölçütü: 24 Aralık'tan 4 ileri hafta, kötümser dahil
  hiç zarar haftası yok**; o zamana kadar bota / canlıya dokunulmaz (28 Aralık: adaylar botta yazılı ama kapalı, §4.16i). (b) Model zaman
  sırasıyla yeniden eğitilip ölçüldü (28 gün pencere, 14 gün yarı ömür, 5x etiketi, sadece Pons dışı): hiçbiri iyileştirmedi → model aynı
  (şişik sınavla; düzeltilmiş sınavla 31 Aralık'ta "5x etiketi + ağırlık" ana yöntemde belirgin iyi, §4.16l).
- **Hedef yumuşadı (kullanıcı, 22 Aralık, aynı gün sonra):** zarar tamamen önlenemiyor, en aza indirilsin. Para yönetimi ve frenler
  (aday 4-5) bunun için denendi. Bota alma ölçütü yine "hiç zarar haftası yok"; değişsin mi konuşulmadı (§0).

### 4.16g "2x ve satılabilir" etiketi (23 Aralık, kullanıcı "ok")
Etiket: 2x **ve** 2x'ten sonra en az bir Fomo satışı (sızıntısız). Honeypot seçimi azaldı (Pons dışı seçimlerin alışta satılamayanı
%30 → %7) ama model daha az Pons dışı, daha zayıf Pons coin seçti: düzeltilmiş sınavda ana yöntem +9.526 → +2.539, eski yöntem
+16.846 → +6.161; 29 Ekim'den ikisi de zararda. Zincirsiz ölçüde iki etiket aynı (~%14 satılabilen 5x). **Karar: model değişmedi.**
Betikler `/mnt/project-files/denetim/etiket/`.

### 4.16h Aynı veriyle aynı sonuç (25 Aralık, kullanıcı: "aynı verilerle aynı sonuçları almamız gerekli")
- **Belirti:** 17, 23 ve 24 Aralık karnelerinde aynı geçmiş günlerin seçimlerinin %6-12'si farklıydı.
- **Hatalar (düzeltildi, 31 Aralık karnesinden):** (1) `profit_study.py` aynı saniyedeki satırları kararsız sıralıyordu → zaman, sonra coin
  (`rise_study.ordered`); (2) `fomo_supply.py` eksik arzı her karnede "şimdiki" değerle okuyordu (Eki-Ara coinlerinin %8'inde sonradan
  değişmiş = gelecek bilgisi) → coinin ilk alım bloğundaki değer, `supply_keep.py` ile `veri` dalında saklı; (3) verinin başından önceki
  lansman zamanları kayan bir tahmindi (4-10 saat hatalı) → gerçek blok zamanları (`pons_launches.py`).
- **Tohum:** sonuç tek bir rastgele tohuma bağlıydı (erken durdurmanın doğrulama payı): aynı veride ana yöntem 14 haftada +$5.650 ile
  +$9.840 arası. 10 tohum testi (28 Aralık, 3 grup): aynı haftanın gruplar arası farkı ortalama tek tohumda $514, 5 tohumda $275,
  10 tohumda $222; satılabilen 5x oranı hepsinde ~%14. Kalan fark en iyi %5 sınırındaki ~%8 seçimden.
- **Karar (kullanıcı, 28 Aralık): karnenin 2x modeli 10 tohumun ortalaması** (`profit_study.SeedMean`); bot da aynı gün geçti (§4.16i).
  "29 Ekim'den beri zarar" her tohumda geçerli; Eylül-Ekim kârının büyüklüğü ve tek haftalar ±$1-2 bin belirsiz, yöntem
  karşılaştırmalarında bundan küçük fark gürültü. Betikler `/mnt/project-files/denetim/tekrar/`.

### 4.16i Bot karneyle aynı ölçüde (28 Aralık, kullanıcı: "her şeyi düzeltelim, hazır olsun")
- **Düzeltilen farklar:** botun modeli 4 Kasım'dan kalma tek tohumdu; seçim eşiği iki günlük sıralama yerine sabit başlangıç eşiğiydi; ilk
  alıcı defterinde 26 Eki – 10 Kas yoktu; `/karne` satış kontrolü, havuzdan çıkış, havuz ücreti ve zincir derinliği saymıyordu; arz ve
  lansman zamanı karnedekinden farklı okunuyordu; canlı eleme V2/V3 satışını denemiyordu.
- **Yeni dosyalar:** `exam.py` (sınavın hesapları, numpy'siz), `picks.py` (8 yöntem, frenler), `chainwatch.py` (zincir geneli rug oranı;
  27 saat kesintisiz izlemeden önce "bilinmiyor"), `model_update.py` (haftalık model; doğrulanmadan kullanılmaz, bozuksa eskisi kalır).
- **Kontrol:** 43 geçmiş seçimde 74 net kâr/zarar rakamı karneyle aynı (fark < $0,5). Haftalık model + iki günlük sıralama, karnenin her
  gün yeniden eğitilen en iyi %5'inin %86'sını seçiyor: botun haftalık rakamı biraz ayrılır, **esas olan Perşembe karnesidir**. Pazar
  freni ilk 20 satılan seçime, zincir freni ilk 27 saate kadar çalışmaz. Betikler `/mnt/project-files/denetim/bot/`.
- **Canlı kontrol (31 Aralık, kurulumdan sonraki ilk seçimler):** aynı veriyle yeniden hesapta 29 Aralık'tan beri tam botun iki seçimi
  çıkıyor. Max alışta satılamaz; GOLD karnenin betikleriyle de −$90 (kötümser −$87). Son 24 saatte puanlanan 7 coin ve Pons indeksi
  (6.566) zincirle aynı. İki bilinen fark: (1) GOLD'un 5. alıcısı üçüncü kontrat çiftindeydi, bot 3 dk geç gördü; eksik dolunca karnede
  −$53 görünmeli. (2) Bot ilk Fomo işleminden 26 saat sonra 5 alıcıya ulaşmayan coini bırakır, karne bırakmaz (Kasım'dan beri karnenin
  194 seçiminden 1'i 24 saatten geç).

### 4.16j Satılamayanları sıralamadan önce elemek (31 Aralık, kullanıcı "ok")
- **Soru:** alışta satılamayan seçim bugün eleniyor ve yeri boş kalıyor. Sıralamadan **önce** çıkarılsa, yerlerine sıradaki satılabilir
  coinler girse ana yöntem iyileşir mi? Ayrı geriye dönük test: önceki 2 günün penceresinde kendi alışında satılamaz çıkanlar en alta
  (gelecek bilgisi yok), slot sayısı aynı; 10 tohumlu model, `--sellable`, aynı hafta sınırları; ikinci, bağımsız kodla aynı seçim.
- **Sonuç** (Pons dışı + yan kural, kasalı; seçim 380 → 462, eklenen 82'nin 30'u da alışta satılamaz):

| | Bugünkü (31 Aralık karnesi) | Önce elemek |
|---|---|---|
| 16 hafta | +7.994, geçen 3/16, zarar haftası 7 | +6.803, geçen 5/16, zarar haftası 9 |
| 29 Ekim'den (9 hafta) | −294 | −1.655 |
| En iyi işlem hariç (haftaların toplamı) | +3.829 (29 Eki'den −1.268) | +2.005 (−3.112) |
| Kötümser | +5.922, 3/16 (29 Eki'den −580) | +4.981, 5/16 (−2.049) |
| İşlem başı (5x kuralı), 5x oranı | +$18,9, %17 | +$13,1, %15 |

- **Neden:** sınırın hemen altındaki satılabilir coinler zayıf: eklenen 52 işlem −$604 (29 Ekim'den sonraki 33'ünde hiç 5x yok).
  "Doğrulanamadı" çıkan seçim bu 16 haftada yok; onları elemek bir şey değiştirmiyor.
- **Karar:** yöntem değişmedi. Betikler `/mnt/project-files/denetim/onceleme/`.

### 4.16k Hangi kazananları kaçırıyoruz (31 Aralık, kullanıcı: "bir şeyler mi kaçırıyoruz")
- **Yöntem (geriye dönük; bot, karne, model, adaylar değişmedi):** 10 Eyl – 30 Ara'da Fomo'da alım gören bütün yeni coinler. **Kazanan** =
  1., 3. ya da 5. Fomo alıcısının fiyatından 3 saat içinde sınavın 5x'i (iki ardışık alım ≥ 5x, 10 sn'den sonra) **ve** 5x'ten sonra
  en az bir Fomo satışı (satılabilirlik vekili; karnenin 95 Pons dışı 5x seçiminde zincir kontrolüyle %80 aynı). Her kazanan ilk
  elendiği adıma yazıldı; hafta 5. alıcı anından (yoksa ilk alımdan), en az 24 saat izlenmiş coinler. 10 tohumlu modelin bütün coin
  puanları yeniden üretildi (karnenin 874 seçimiyle birebir aynı); sayılar ikinci, bağımsız kodla aynı çıktı. Kaçan kazananlar ve
  gevşetilen dilimler sınavın kendisiyle ölçüldü (zincir olayları, derinlik, satış kontrolü, yan kural, sınırsız kasa).

| Kazananın elendiği adım | 10 Eyl – 28 Eki (7 hafta) | 29 Eki – 30 Ara (9 hafta) |
|---|---|---|
| Yeni coin · 5. alıcıya ulaşan | 53.907 · 16.028 | 8.905 · 2.217 |
| **Kazanan** | **2.374** | **137** |
| 5. alıcıya hiç ulaşmadı | 23 | 5 |
| 5. alıcıdan önce yükselmiş (5. alıcının fiyatından 5x yok) | 1.195 (%50) | 92 (%67) |
| Pons (ana yöntem almıyor): en iyi %5'te / altında | 84 / 770 | 2 / 22 |
| Pons dışı, en iyi %5'in altında | 269 | 13 |
| Pons dışı, en iyi %5'te ama alışta satılamaz (zincir) | 4 | 0 |
| **Seçildi** | **29** | **3** |

| Adımı gevşetmek, 29 Eki – 30 Ara (sınav, yan kural, sınırsız kasa) | Giren coin | Satılabilir 5x | Net |
|---|---|---|---|
| Pons dışı, en iyi %5 → %15 | 128 (48'i alışta satılamaz, alınmadı) | 2 | **−$3.131** |
| Pons dışı, %15'in altı | 1.222 | 11 | ≈ −$38.000 (120 kaybedenlik örneklem: coin başı −$35; 11 kazanan +$4.101) |
| Pons, en iyi %5 (eski yöntem) | 28 | 2 | +$393 |
| Pons, %5-15 | 82 | 7 | +$1.332 (19 Kas haftası tek başına +$833) |
| Pons, %15'in altı | 617 | 14 | ≈ −$11.000 (80 kaybedenlik örneklem: coin başı −$25; 14 kazanan +$3.887) |
| Kıyas: ana yöntem (Pons dışı, en iyi %5) | 86 (57'si alışta satılamaz, alınmadı) | 3 | −$296 |

- **Zamanlama:** kaçanların çoğu 5. alıcı gelmeden yükselmiş; 29 Ekim'den beri 92'nin 62'si sadece ilk Fomo alımının fiyatından 5x
  (bu 92 coinde 5. alıcıdaki fiyat ilk alımın medyan 3,3 katı). Daha erken an kazanan oranını artırmıyor: Pons dışı 1. alıcıda %1,0, 3.'de %1,4, 5.'de %1,1
  (Pons %2,3 / %3,2 / %3,2; Eyl-Eki Pons dışı %3,7 / %5,1 / %5,1).
- **5. alıcıda yakalanabilir olanlar** (40: 16 Pons dışı, 24 Pons): kaçan 34'ün sınav değeri +$11.011 (13 Pons dışı +$4.830, 21 Pons
  +$6.181; zincirde kontrol edilen 14'ün hepsi satılabilir). Ama sıralamaya dağılmışlar (13 Pons dışının 11'i %15'in altında); hepsini
  almak ~2.000 kaybedeni de almak demek.
- **Kesim:** Eyl-Eki'de %5-15 dilimi iyiydi (417 işlem, 50 5x, +$6.413; 0,90-0,95 tek başına +$5.668). 29 Ekim'den beri her dilim zararda.
- **Pons:** 29 Ekim'den beri kaybettirmeyen tek gevşetme. Karnenin kendi "bütün seçimler + yan kural" satırı (31 Aralık): 16 haftada
  +$11.452, 5/16 ↔ ana +$7.994, 3/16; 29 Eki'den +$96 ↔ −$294. Ama kârın çoğu tek hafta (19 Kas) ve fark gürültü sınırında (§6 kural 13).
  11 Kasım "sadece Pons dışı" kararının dayanağı şişik ölçümdü (`DENETIM.md` §1).
- **Model neyi sıralıyor:** puanı satılamayan 5x'leri (AUC 0,86 / 0,84) satılabilir 5x'lerden (0,67 / 0,69) çok daha iyi ayırıyor; tek
  kriter "son 10 dk alım $" satılabilir 5x'leri model kadar ya da daha iyi sıralıyor (0,69 / 0,75). Kaçan Pons dışı kazananlar
  seçilenlerden yavaş ve küçük (Eyl-Eki medyan: 5. alıcıya 4,6 ↔ 1,4 dk, toplam alım $410 ↔ $1.390), diğer kesim altı coinlerden
  hızlı ve büyük.
- **Modelin görmediği — likidite kimde:** 29 Ekim'den beri en iyi %5'teki 86 Pons dışı seçimin 57'si "kontratın kendisi" (28) ya da
  "ekleyen cüzdanda duran PositionManager pozisyonu" (29) sınıfında, hepsi alışta satılamaz. Satılabilir 5x oranı (V4 havuz dosyaları,
  ilk likidite ekleyen, 21 Aralık'a kadar) launchpad sınıfında en yüksek: Eyl-Eki %8,5, Kas-Ara %3,4 (PositionManager %3,3 / %0,6,
  "kontratın kendisi" %7,3 / 0). Sınıflanabilen 11 kaçan Pons dışı kazananın 7'si launchpad.
- **Tavan:** 29 Ekim'den beri 5. alıcıda satılabilir 5x yapan coin haftada 0-8 (toplam 40). Hiç kaybeden almadan hepsini seçsek bile
  12 Kas (1) ve 24 Ara (0) haftalarında +$500 imkânsızdı.
- **Düzeltilmiş sınavla tekrarlanmaya değer (burada yapılmadı; (1) 31 Aralık'ta yapıldı, §4.16l):** (1) yeniden eğitim varyantları (§4.16f b: 28 gün pencere, 14 gün yarı
  ömür, 5x etiketi, sadece Pons dışı eğitim; 22 Aralık sabahı şişik sınavla ölçüldü), çünkü model bugün sıralama gücünü satılamayan
  coinlere harcıyor; (2) holder kriterleri modeli (§4.12-4.15, şişik), satılamayanı ayırmaya yarayabilir. Pons için yeniden ölçüm
  gerekmiyor, karne zaten gösteriyor (karar kullanıcının). **Gerekmeyenler:** %10 pay (yukarıdaki dilimler yanıtlıyor), seçim anı / 3.
  alıcı (taban oran aynı), stop-loss ve giriş kuralları (zararlar uyarısız boşaltma, düzeltmeden etkilenmeyen bulgu), 15 dk kuralı.
- Betikler, tablolar, coin başı sonuçlar `/mnt/project-files/denetim/kacan/`.

### 4.16l Yeniden eğitim varyantları düzeltilmiş sınavla (31 Aralık, kullanıcı: "Yeniden eğitimi tekrar ölç")
- **Yöntem (geriye dönük; bot, karne, model, adaylar değişmedi):** 22 Aralık'ta şişik sınavla denenen dört varyant (betikleri
  kaydedilmemişti, aynı tarifle yeniden yazıldı): son 28 gün penceresi; 14 gün yarı ömürlü ağırlık; 3 saatte 5x etiketi (sınavın 5x'i:
  iki ardışık alım ≥ 5x) + aynı ağırlık; sadece Pons dışı coinlerle eğitim. Hepsi 10 tohumun ortalaması, her gün yalnız o günden ≥ 6
  saat önce bilinen etiketlerle; kesim (%5), sıralama ve hafta sınırları karneyle aynı. Karnede olmayan ~1.000 yeni seçimin zincir
  olayları, derinliği ve satış kontrolü indirildi (eksik 0). Taban (bugünkü model) karnenin 874 seçimini ve rakamlarını birebir veriyor.

| Ana yöntem (Pons dışı + yan kural, kasalı) | 16 hafta (geçen) | 29 Eki'den, 9 hafta | En iyi işlem hariç, 29 Eki'den | Kötümser: 16 hafta · 29 Eki'den | Aday 1 (V4 + %15): 29 Eki'den |
|---|---|---|---|---|---|
| Bugünkü model | +7.994 (3/16) | −294 | −1.268 | +5.922 · −580 | −1.427 |
| 28 gün penceresi | +7.104 (3/16) | −609 | −1.513 | +4.982 · −792 | −1.308 |
| 14 gün yarı ömür | +9.940 (5/16) | +30 | −1.368 | +7.930 · −355 | −2.026 |
| **5x etiketi + 14 gün ağırlık** | **+14.437 (7/16)** | **+1.210** | −1.355 | +9.821 · +802 | −998 |
| Sadece Pons dışıyla eğitim | +7.865 (5/15) | −337 | −1.242 | +5.674 · −615 | −1.852 |
| Bugünkü model, tohum 10-19 · 20-29 | +7.726 · +8.753 | −307 · +35 | −1.187 · −1.131 | +5.921 · +6.439; −542 · −252 | −1.483 · −1.434 |
| 5x + ağırlık, tohum 10-19 · 20-29 | +12.323 · +15.234 | +1.369 · +1.343 | −1.196 · −1.222 | +8.281 · +10.272; +960 · +955 | −607 · −1.391 |

- **"5x etiketi + ağırlık" üç tohum grubunda da önde:** aynı tohum grubuyla kıyasla 16 haftada +$4,6-6,5 bin, 29 Ekim'den +$1,3-1,7 bin
  fazla (kötümserde de). Eyl-Eki farkının neredeyse hepsi ilk iki haftadan (10-23 Eyl, eğitim verisi 1-2 haftalıkken: +3.690 ↔ −1.492); 24 Eyl – 28 Eki aynı (+9.537 ↔ +9.780).
  29 Ekim'den beri 54 ↔ 29 işlem; bugünkü modelin tek başına aldığı 15 seçim −$1.101 (hiç 5x yok), bu varyantın tek başına aldığı 40
  seçim +$404 (4 5x). Puanın satılabilir 5x için AUC'si 0,72 / 0,78 ↔ 0,67 / 0,69 (Eyl-Eki / Kas-Ara), en iyi %5'te satılabilir 5x
  Eyl-Eki 45-47 ↔ 32-34, Kas-Ara 7 ↔ 2-3 (üç grupta aynı). Satılamayan 5x'e de yöneliyor (AUC 0,90 / 0,85), satış kontrolü onları almıyor.
- **Zayıf yanlar:** 29 Ekim'den en iyi işlem hariç yine zarar (tabanla aynı): kâr haftaların tek büyük işleminden. 29 Ekim'den sadece
  10 Ara haftası +$500'ü geçiyor. Aday 1'de (V4 + %15) tutarlı değil (16 haftada 13,7-20,7 bin ↔ 14,6-16,1 bin), 29 Ekim'den hepsi zararda.
  4 varyantın en iyisi geriye bakarak seçildi → ileri haftada sınanmadan bota girmez. Kazançlardan 5'i ($1.533) 5x'ten sonraki saatte
  Fomo'da kimsenin satmadığı coinlerden (zincirde satılabilir). 22 Aralık'ta (şişik sınav, aday 1) "5x etiketi en kötü" çıkmıştı.
- **Diğerleri:** 28 gün penceresi kötü; yarı ömür tek başına biraz iyi ama tohum gürültüsü içinde; sadece Pons dışıyla eğitim aynı.
- **İkinci göz:** 5x etiketi ayrı kodla hesaplandı (26.650 satırda 0 fark); üç ayrı 10 tohumluk grup; büyük kazançlar 5x'ten sonraki Fomo
  satışlarıyla kontrol edildi (çoğunda yüzlerce farklı satıcı). Etiketin ağırlıksız hali ayrıca denenmedi.
- **Karar (kullanıcı, 31 Aralık): karnede aday olarak izleniyor**, 7 Ocak karnesinden "Aday model" bölümü (ana yöntem + kötümser, aynı
  hafta sınırları). `profit_study.py`'nin `x5w` modeli (etiket `hit5x` = sınavın 5x'i, testi var), `weekly_exam.sh` seçimleri
  `picks_x5w`, derinliği `pool_depth_x5w`, satış kontrolünü `sellable_x5w` olarak `veri` dalına koyar; bu ölçümün geçmiş seçimleri 31
  Aralık'ta önceden kondu (bugünkü veriyle 877/877 seçim, +14.437 / kötümser +9.821 birebir). Haftalık görevin talimatı da güncellendi:
  rapor aday modelin haftasını bir satırla verir, §4.16c "Adaylar" satırına yazar. Sınav ~5 dk uzar. Bot, karnenin ana modeli ve diğer
  adaylar aynı; bota almak ayrı karar. Betikler `/mnt/project-files/denetim/egitim/`.

## 5. Denenip bırakılanlar (neden)

| Deneme | Sonuç |
|---|---|
| "Bot alır, 1 saat tutar" + 915 çıkış stratejisi, $ kâr/kayma hesapları (1–2 Ekim) | Hedef dışı: satış kararı kullanıcının. Silindi (`exit_search`, `scan_trade`, `scan_export`, `rise_build`). |
| DexScreener 5-30 dk örnekleriyle ölçüm | Zincir fiyatlarına göre 2-3 kat iyimser → silindi |
| Momentum v1/v2, rug riski, ÇIK/DİKKAT | Zincir verisiyle kanıtlanmadı → silindi (momentum yerine 2. adımda 2x ihtimali gelecek) |
| Mezuniyet öncesi Pons takibi, zincirde çok erken an (curve) | İsabet artmıyor → silindi (`curve_*`) |
| Cüzdan kopyalama | Cüzdan başarısı kalıcı değil (korelasyon ~0,1) |
| GoPlus | Pons coinleri aynı şablon; geçmiş testine yaramıyor (canlıda ek kontrol olabilir, 1. adımda bakılır) |
| Geliştirici geçmişi (yükseliş için) | Geliştiricilerin %88'i tek coin çıkarıyor; ayırmıyor (güvenlik için 1. adımda bakılır) |
| İşlem günlüğü (`/aldim`, `/sattim`) | Kullanıcı istemedi, geri alındı |
| X/Twitter sosyal sinyaller | Ücretli → yok |
| Tüm-pazar (curve + V4) kriterleri, 5. Fomo alıcısına kadar (B5, 11-12 Ekim) | Yarım veriyle %5'te 2x +4-8 puan, güven aralığı içinde, gün gün kararsız, %1'de kötü → kapatıldı (§4.9) |
| pump.fun (yeni coin, büyük coin, hacim patlaması; Ekim) | Sürekli kâr yok → bırakıldı (§4.5c-4.5e) |
| BNB (Ekim – Kasım) | Gerçek derinlikle sınavı geçemedi → bırakıldı, toplayıcı kapalı (§4.17) |
| 15 dk riskli kuralı (Ekim – Kasım) | Sınavda 7/8 → 6/8 → kaldırıldı (§4.16d) |
| Haftalık yeniden eğitim ve ana ↔ holder karşılaştırması | Faydası gösterilemedi → 11 Kasım'da bırakıldı |
| "2x ve satılabilir" etiketi (23 Aralık) | Honeypot seçimi azaldı, satılabilir kazanan artmadı; düzeltilmiş sınavda daha kötü → model değişmedi (§4.16g) |
| Satılamayanları sıralamadan önce elemek (31 Aralık) | Yerlerine giren satılabilir coinler kaybettirdi: +$7.994 → +$6.803, 29 Eki'den −$294 → −$1.655 → yöntem değişmedi (§4.16j) |

## 6. Ölçüm kuralları (her biri bir kez sahte sonuç üretti)

1. **Gelecek bilgisi yok:** Kriter sadece bildirim anına kadarki veriden hesaplanır.
2. **Bildirim fiyatı o anda bilinen son fiyattır** (son alım). Gelecekteki bir işleme bağlanmaz ("sonraki alımın
   fiyatı" değil). Son 3 alımın ortancası da olmaz: yükselen coinde son fiyatın gerisinde kalır ve 2x'i şişirir
   (2 Ekim: %28,5 → gerçek %25,9; hızlı yükselenlerde %36 → %31).
3. **Evren seçimi yok:** "İleride Fomo'ya gelen / en az N alım daha gelen coinler" gibi bir seçim gelecek bilgisidir.
   O anda bilinen bütün coinler sayılır.
4. **2x iki ardışık alımla tutulmalı.** Fomo toplu işlemlerinde ~%5 satış fiyatı bozuk; tek basım 2x sayılmaz. Coin
   başına tavan 100x.
5. **Düşüş ve son değer tüm işlemlerden okunur** (sadece alımlardan değil). Ölü coin (6 saat işlem yok) yarı fiyat.
6. **Yol sırası korunur:** iki olaylı kurallarda hangisi önce olduysa o geçerli.
7. **Süresiz 2x, veri sonuna dikkat:** veri bitmeden önce yeterince izlenmemiş coin "2x olmadı" sayılmaz; ya
   yeterli izleme süresi olanlar sayılır ya da "henüz bilinmiyor" ayrı gösterilir.
8. **Doğrulama:** kriter görmediği günlerde sınanır (kayan pencere); gün gün sonuç ve hata payı; "en iyi %1 hariç"
   şans kontrolü. Sonuç fazla iyiyse önce hata aranır.
9. **2x seçim ölçüsü brüttür** (kullanıcı kararı); yöntem sınavı (`scorecard.py`) ise 10 Kasım'dan beri masraflar dahildir.
10. **Eksik veri de bilgi taşır.** Bir özelliğin dolu ya da boş olması gelecekteki bir koşula bağlı olmamalı. Örnek
   (2 Ekim): arz sadece "toplam 20+ işlem gören" coinler için çekilmişti → FDV'nin boş olması "bu coin ölecek"
   demekti, modele gelecek sızıyordu. Arz artık 3 alıcıya ulaşan her coin için çekiliyor.
11. **Satılabilirlik (22-23 Aralık):** her seçim alış anında ve satış anında satış simülasyonundan geçer (`sell_check.py`, botun
   `sell_gate`'iyle aynı); alışta satılamayan alınmaz, sonradan satılamayan kısım 0. Satılamayan coinin 2x/5x'i kâr değildir: fiyatı
   sadece alımla yükselir. Bu kontrol olmadan ana yöntemin geçmiş kârının ~%80'i sahteydi (`DENETIM.md`). Sınav botla aynı kuralı
   uygulamalı: bot neyi elemişse sınav da elemeli.
12. **Çıkış fiyatı havuzun kendi fiyatından okunur** (alarmdan bu yana havuz fiyatının hareketi). Son Fomo fiyatlarının medyanı son
   dakikada çöken coinde fazla yüksek kalır (22 Aralık: −%55 yazılan, gerçek −%98,6).
13. **Bağımsız kontrol:** büyük bir sonuç başka bir kodla (aynı sınav koduyla değil) tekrar hesaplanmadan kesinleşmiş sayılmaz. Haftalık
   fark, karneden karneye oynamanın (ince haftalarda $60-400) içindeyse karar dayanağı olmaz.
14. **Tekrarlanabilirlik (25 Aralık):** aynı girdi aynı sonucu verir. Sıralamalar kararlı (zaman, sonra coin); ağdan okunan ve sonradan
   değişebilen değer o anki bloktan okunup saklanır (arz); tahmin veri büyüyünce kaymaz (lansman zamanı). Tek modelin hafta sonucu
   tohuma göre ±$1-2 bin oynar: tek çalıştırmayla küçük farka karar verilmez (§4.16h).

## 7. Veri ve araçlar

**Proje dosyaları** (`/mnt/project-files/`): `dogrulama/` (22 Aralık bağımsız kontrol: rapor, betikler, seçim başı satılabilirlik),
`denetim/` (23 Aralık geriye dönük denetim: karneler, betikler, `main_flags.parquet`, `sellable_all.parquet`, `label.parquet`;
`etiket/` §4.16g, `tekrar/` §4.16h, `bot/` §4.16i, `onceleme/` §4.16j, `kacan/` §4.16k, `egitim/` §4.16l).

**Arşiv:** `veri` dalı, içeriği `docs/VERI.md`. Kökte günlük parquet (1 Eylül – 10 Kasım tam), sonrası `robinhood/<gün>/` (bottan her
gece, sunucunun `.env`'indeki `VERI_GITHUB_TOKEN` ile; 29 Aralık'ta yenilendi). İşlenmiş dosyalar `arastirma/<gün>/` ve `arastirma/haftalik/`.
Ortamı kurma: yukarıda "Araştırma ortamını kurmak". **Botun kaçırdığı gün (11 Kasım'dan sonra):** `robinhood_fill.py <veri klasörü> <gün>`
→ `veri` dalına commit/push. Köke yeni parquet **koyma** (`fomo_download` + `data_export`): `solana_import` kökteki son bloktan
önceki bütün `robinhood/` günlerini atlar, 11 Kasım sonrası silinmiş gibi olur. Haftalık görevin talimatı da buna göre
(31 Aralık, kullanıcı kararı: kör gün `robinhood_fill.py` ile doldurulur, sonra sınav fomo.db'den yeniden kurulur).

**Kullanılan betikler (`scripts/`)** — bırakılan araştırmaların betikleri de depoda durur, listesi `docs/ARSIV.md` §7:

| Tür | Betik | Ne yapar |
|---|---|---|
| Veri | `fomo_download.py` | Zincirden bütün Fomo işlemleri (günde ~300k) |
| Veri | `data_merge.py` | Yeni indirilen işlemleri ana veritabanına ekler |
| Veri | `data_export.py` / `data_import.py` | `veri` dalı arşivi |
| Veri | `fomo_supply.py` | Coin arzları (FDV için), coinin ilk alım bloğunda (§4.16h) |
| Veri | `robinhood_fill.py <veri> <gün>` | Botun bir günde kaçırdığı Fomo işlemlerini zincirden `robinhood/<gün>/` dosyasına ekler |
| Veri | `supply_keep.py` | Arzları veri dalında saklar, eski değeri değiştirmez (haftalık sınav) |
| Veri | `pons_launches.py` | Bütün Pons lansmanları (token, curve, geliştirici) |
| Veri | `solana_import.py --chain robinhood` | `veri` dalındaki `robinhood/` günlerini işlem veritabanına yükler (adı eski) |
| Araştırma (2. adımın temeli) | `winner_study.py` | Fomo 3./5./10./20. alıcı anları + özellikler + sonraki zirve |
| Araştırma (3. adım) | `profit_study.py` | Modeli işlemin net getirisiyle eğitir; 2x / kâr>0 / getiri modelleri hafta hafta; karnenin 2x modeli ve aday `x5w` modeli (§4.16l) |
| **Standart sınav** | `scorecard.py` | Kullanıcının test ölçütü: haftalık kasa, sabit tutar, alış gecikmesi, dolar hedefi; her yöntem bununla ölçülür (§4.16) |
| **Standart sınav** | `pool_depth.py` | Seçimlerin havuz derinliği + ücreti zincirden (§4.16b); `--reuse` eski ölçümü kullanır, sadece yeni seçimler ölçülür |
| **Standart sınav** | `risk_flags.py` | Botun rug bayrağı (son havuzun hook'u + bugünkü `owner()`) seçimler için → `scorecard.py --risky` (§4.16d) |
| **Standart sınav** | `sell_check.py` | Satış kontrolü alış / 5x / satış bloğunda → `scorecard.py --sellable` (§6 kural 11): V4 botun satış simülasyonu, V2/V3/havuzu bilinmeyen Pons dışı seçimler transfer testi (Fomo executor'a ve havuza transfer; geçmişte 14/14 bot simülasyonuyla aynı, `DENETIM.md` §7) |
| **Standart sınav** | `lp_control.py` | V4 likiditesi kimde (alış anına kadar) → `scorecard.py --ctrl` (§4.16f aday 2-3) |
| **Standart sınav** | `v4_chain.py` | Bütün Robinhood V4 havuzlarının özeti zincirden → zincir geneli fren `--market-rug`; havuz anahtarları `sell_check.py`'ye |
| **Haftalık görev** | `paper_export.py --out` | Botun modeli: karnenin 10 tohumlu modeli JSON olarak, scikit-learn ile karşılaştırılmış (§4.16i) |
| **Haftalık görev** | `weekly_exam.sh` | Sınavın tamamı tek komutla (veri → seçimler → zincir olayları → derinlik → karne; `PUSH=1` `veri` dalına `arastirma/haftalik/`), §4.16c |
| Araştırma (B6) | `after5x.py` | 5x'ten sonra satış kuralları (hemen / yarısı + T dk / T dk / iz), zincirdeki gerçek fiyatla; `--fetch` 5x yapanların zincir olaylarını indirir |
| Araştırma (A10) | `exit_truth.py` | Seçimlerin çıkış anındaki gerçek fiyatı: curve + V4 havuzlarındaki bütün işlemler, net likidite çekilmesi |
| Araştırma (1. adım) | `trust_export.py` | Güven puanı modelini eğitir → `rhscanner/trust_model.json` |
| Kontrat | `compile_contracts.mjs` | `contracts/` derlemesi (solc 0.8.26, viaIR) |

**Git dalları:**

| Dal | Ne |
|---|---|
| `claude/fomo-coin-scanner-app-mhz9rk` | **Asıl proje dalı.** Sunucu buradan kurulur. |
| `ccr-...` / `claude/...` | Oturum dalları; her değişiklik bunlara ve asıl dala birlikte gönderilir. Silinmiyorlar (kullanıcı kararı). |
| `veri` | Araştırma verisinin arşivi (günlük parquet). |
| `main` | GitHub'ın boş ilk dalı, kullanılmıyor. |
