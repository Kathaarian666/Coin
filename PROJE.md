# Fomo Coin Tarayıcı — Proje Belgesi

Son güncelleme: 31 Aralık 2026 (son sınav 31 Aralık; Fomo üçüncü kontrat çiftine geçiyor, §0; bot karnenin ölçüsünde, §4.16i; geriye dönük denetim `DENETIM.md`: 22 Aralık öncesi kâr rakamları şişikti; satılamayanları sıralamadan önce elemek denendi, iyileştirmedi, §4.16j). Projenin güncel tek özeti: amaç, durum, geçerli bulgular,
sıradaki işler. Eski ayrıntılar **`docs/ARSIV.md`**'de, aynı § numaralarıyla; yeni oturumda okunması gerekmez.

**Bu belgeyi kısa tut:** eskiyen durum ve haftalık notlar arşive taşınır, burada bir satırlık sonuç kalır. Biten iş §0'dan silinir.

## Yeni sohbete devir — yeni oturum ÖNCE BUNU okusun

### Projenin amacı (kullanıcı, 10 Kasım — eski hedeflerin yerine)
**"Amacım test yapmak: kârlı bir yöntem bulabilir miyiz. Bot, kurulum ve canlıya geçiş ikincil. Önce testte tatmin edici
sonuç, sonra canlı."** Gerçek parayla deneme önerilmez. 28 Aralık'ta kullanıcı botun da karneyle aynı hale getirilip hazır
tutulmasını istedi (§4.16i); bunun dışında yeni bot özelliği yapılmaz.

### Test ölçütü (her yöntem bununla ölçülür: `scripts/scorecard.py`)
Haftalık kasa **$1.000**, işlem başı **$100**, alış gecikmesi **10 sn** (ileride otomatik işlem düşünülüyor; kullanıcının
tepki süresi etken değil), masraflar dahil, modelin görmediği haftalar. **Geçme: haftada en az +$500 net.** (Eski "haftada
kasa 2x" hedefi kalktı.) Yanında gösterilenler: en iyi işlem hariç kâr; kötümser koşul (`--depth-scale 0.5 --delay 30`).

### Nerede duruyoruz
- **Ana yöntem (kullanıcı, 11 Kasım):** 5. Fomo alıcısında 2x modelinin en iyi %5'i, **sadece Pons dışı** coinler + **yan kural**
  (5x'te yarısını sat, kalanını 10 dk sonra; 5x gelmezse 3 saatte hepsini). Eski yöntem (hepsi, 5x'te sat) sadece kıyas için.
- **Denetim (23 Aralık, `DENETIM.md`):** 22 Aralık'a kadar sınav satılamayan (honeypot) coinleri satılmış sayıyordu. Düzeltilmiş
  sınavla ana yöntem 14 haftada **+$8.790** (yayınlanan +$44.370; kârın ~%80'i satılamayan coinlerden), tam haftalar **5/13**.
  Gerçek kâr sadece **24 Eyl – 28 Eki**; 10-23 Eylül zararda. Tablo §4.16c.
- **Son sınav (31 Aralık, 10 tohumlu modelle ilk karne):** 24 Aralık haftası **+$217, KALDI** (en iyi işlem hariç −$35, kötümser
  +$198, eski yöntem +$215; 6 seçim, 3'ü alışta satılamaz). Kârın hepsi tek coinden (+$251). Yeni modelle tam haftalar **3/16** (1, 8 ve
  15 Eki; tablodaki eski modelle 5/15), 29 Ekim'den beri 9 haftada **−$294**, hiçbiri geçmedi. Tablo ve not §4.16c.
- **⚠️ Fomo'nun üçüncü kontrat çifti (§0):** 30 Aralık ~22:00 UTC'den beri alımların ~yarısı burada. Kod ve sunucu 31 Aralık'ta düzeldi.
  Bu karnede 30 Aralık'ın 329 alımı eksikti (sonradan dolduruldu; o akşamın seçimleri 7 Ocak karnesinde değişebilir).
- **Neden (§4.16e, denetim):** pazar küçüldü (satılabilen 5x coin haftada 538 → 1-8); 3 Aralık'tan beri V2 rug dalgası; model
  satılamayan coinlere yöneliyor (etiket alımlarla ölçülüyor; Pons dışı seçimlerin %21-75'i alışta satılamaz).
- **"2x ve satılabilir" etiketi (23 Aralık, §4.16g):** denendi, iyileştirmedi (honeypot seçimi azaldı ama satılabilir kazanan
  artmadı; Kas-Ara yine zararda) → model aynı.
- **Tekrarlanabilirlik (25 Aralık, §4.16h):** aynı veriyle farklı sonuç üreten 3 hata düzeltildi (sıralama, arz, lansman zamanı;
  31 Aralık karnesinden). Tek tohumlu model keyfiydi (aynı veride ana yöntem 14 haftada +$5.650 ile +$9.840 arası); **kullanıcı
  kararı (28 Aralık): karnenin modeli 10 tohumun ortalaması**, 31 Aralık'tan. Bu yüzden 31 Aralık karnesinin geçmiş haftaları 24
  Aralık'takinden farklı çıkacak. 29 Ekim'den beri zarar her tohumda var.
- **Adaylar (22 Aralık, §4.16f):** düzeltilmiş hesapta hiçbiri zararsız değil (Kas-Ara ~$0-400). 24 Aralık'tan itibaren karne satış
  kontrollü; bota alma ölçütü 4 ileri hafta, kötümser dahil zarar haftası yok.
- **Satılamayanları sıralamadan önce elemek (31 Aralık, kullanıcı "ok", §4.16j):** boşalan yerlere sıradaki satılabilir coinler girince
  ana yöntem 16 haftada +$7.994 → **+$6.803**, 29 Ekim'den −$294 → **−$1.655** (geçen hafta 3 → 5). İyileştirmedi; karne ve bot aynı.
  "Doğrulanamadı" çıkan seçim bu 16 haftada hiç yok, onları elemek bir şey değiştirmiyor.
- **Bot (28 Aralık, kullanıcı: "her şeyi düzeltelim, hazır olsun", §4.16i):** karnenin modeli, seçim eşiği ve ölçüsü bota taşındı
  (satış kontrolü, gerçek çıkış fiyatı, masraf, derinlik). Adaylar ve iki fren botta yazılı ama **kapalı** (`/yontem`), `/canli` kapalı.
  Model her Perşembe sınavından sonra kendiliğinden yenilenir; ilk yenisi 31 Aralık sınavıyla `veri` dalına kondu (29 Aralık
  akşamına kadarki veri; bot yükledi mi §0). Sunucuya **29 Aralık'ta kuruldu**, `/model` "10 tohumun ortalaması" gösteriyor
  (kullanıcı); 31 Aralık'ta üçüncü kontrat çifti için yeniden güncellendi.
- **Gece veri gönderimi:** `VERI_GITHUB_TOKEN` **29 Aralık'ta yenilendi** (kullanıcı; sunucuda `~/Coin/.env`). 30 ve 31 Aralık
  gönderimleri `veri` dalına geldi. Yeni token'ın bitiş tarihi kayıtlı değil.
- **Haftalık görev:** Perşembe 08:53 İstanbul, `trig_01FWthyECauW2xYUgpiRz1u5` → `PUSH=1 bash scripts/weekly_exam.sh` → §4.16c
  tablosu ve bu bölüm güncellenir. Aynı görev botun modelini de `veri` dalına koyar (`bot_model.json`).

### Sıradaki işler
Açık işlerin tek listesi §0'dadır.

### Araştırma ortamını kurmak (yeni oturum)
- Hazır dosyalar: `veri` dalı `arastirma/2026-11-10/` (`winners.parquet`, `picks_top5.parquet` 802 seçim,
  `events_top5.jsonl.gz` zincir olayları). Kısmi klon (dal 3,7 GB, tamamını çekme):
  `git fetch --depth 1 --filter=blob:none origin veri` + `git sparse-checkout set --no-cone '/arastirma/' '/*.parquet' '/robinhood/' '/bnb/'`.
- İşlem veritabanı (`fomo.db`) depoda yok: parquet arşiv (`veri` kökü) **10 Kasım sonuna kadar tam** (11 Kasım: 3 Ekim – 10 Kasım
  zincirden yeniden indirildi), sonrası `robinhood/<gün>/` (bot 10 Kasım'dan beri ikinci kontrat çiftini, 31 Aralık'tan beri üçüncüyü de görüyor, §0). En kolayı
  `bash scripts/weekly_exam.sh` (fomo.db'yi kurar: `data_import` + `solana_import --chain robinhood` + `fomo_supply` +
  `pons_launches`, ~8 dk; ardından sınavın tamamı). `winner_study.py` ~7 GB RAM ister.
- Karneyi yeniden üretmek: `python scripts/scorecard.py fomo.db picks_top5.parquet events_top5.jsonl.gz`
  (`--fetch` eksik olayları indirir; `--bank`, `--stake`, `--delay`, `--depth-scale`, `--top`).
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
| Botun yeni sürümü (§4.16i, 29 Aralık'ta kuruldu): 31 Aralık sınavı `bot_model.json`'ı `veri` dalına koydu; bot yükledi mi (`/model`), `/karne` ve `/durum` makul mü | kullanıcı Telegram'dan bakacak |
| Seçim payı %10 (§4.11, §4.16d: kararlı değil) | ertelendi |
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
- Kör bot alarmı (`watchdog.py`): 30 dk işlem yoksa ya da işlem sayısı birden düşerse Telegram'a yazar.
- pump.fun ve BNB toplayıcıları kapalı. Ayrıntı ve eski sürümler: `docs/ARSIV.md` §3.

## 4. Bulgular

Her satır bölümün sonucudur; ayrıntı `docs/ARSIV.md`'de aynı numarayla. Aşağıda tam metni duranlar: §4.16c, §4.16e, §4.16f.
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

### 4.16c Haftalık sınav (11 Kasım, devir iş 3)

Her Perşembe görev `PUSH=1 bash scripts/weekly_exam.sh` çalıştırır (~1 saat; zincir RPC'si gerekir): `veri` dalından fomo.db
(parquet arşivi + `robinhood/` günleri) → son 14 günün günlük işlem sayısı (birden düşüş = bot kör) → `winner_study` (3 Eylül'den)
→ `profit_study` (10 Eylül'den walk-forward, 5. alıcı, 2x modeli = 10 tohumun ortalaması (28 Aralık'tan), en iyi %5) → `scorecard --fetch` → `pool_depth --reuse` →
`lp_control.py` → `v4_chain.py` → `sell_check.py` (satış kontrolü: aday seçimleri, sonra ana karnenin bütün Pons dışı seçimleri;
V4 botun simülasyonuyla, V2/V3/havuzu bilinmeyen transfer testiyle, 24 Aralık'tan; Pons kontrol edilmez) → karne (başlık varyantı: ölçülen derinlik + havuz ücreti, V4 taban %1,48; kötümser: derinlik ×0,5, 30 sn). Kalıcı dosyalar
`veri` dalında `arastirma/haftalik/` (seçimler, zincir olayları, derinlik; her hafta üzerine yazılır) + `karne_<gün>.txt`.
Geçmiş haftaların seçimleri karneden karneye değişiyordu (ince haftalarda $60-400): nedeni bulundu ve düzeltildi, model 10 tohumun
ortalaması oldu (§4.16h, 31 Aralık karnesinden). Aynı veri artık aynı seçimi veriyor; geçmiş bir günün verisi sonradan değişirse
(ör. 30 Aralık'ın doldurulan alımları) o günün seçimleri yine değişebilir.

Hafta sınırları ilk seçimden (10 Eylül 00:17 UTC) 7'şer gün; haftalık eski notlar ve 23 Aralık öncesi tablo arşivde.
**24 Aralık'tan itibaren karne satış kontrollü** (`--sellable`, §4.16f): yeni haftalar doğrudan karnenin ana bloğundan yazılır.

Ana yöntem tablosu (23 Aralık denetimi, `DENETIM.md` §2: 17 Aralık seçimleri, satış kontrolü + 3 saat çıkışı havuzdan; "yayınlanan" =
satış kontrolü olmadan, şişik; 17 Ara satırı 24 Aralık, 24 Ara satırı 31 Aralık karnesinden). Tam haftalar **ana 5/15 · eski yöntem 6/16** (12 Kas haftasında ana yöntemde
işlem yok, sayılmadı; yayınlanan 17 Aralık'a kadar 7/14 · 10/14):

| Hafta | Pons dışı seçim (alışta satılamaz) | **Ana: Pons dışı + yan** (en iyi hariç) | Ana kötümser | Eski yöntem (hepsi, 5x) | Yayınlanan ana | Sonuç (ana) |
|---|---|---|---|---|---|---|
| 10 Eyl | 72 (12) | −913¹ (−974) | −905 | +2.662 | +9.004 | kaldı |
| 17 Eyl | 65 (24) | −604 (−1.210) | −896 | −925¹ | +17.981 | kaldı |
| 24 Eyl | 38 (5) | +867 (+63) | +823 | +2.968 | +3.293 | geçti |
| 1 Eki | 35 (1) | +4.100 (+3.411) | +3.567 | +5.018 | +4.114 | geçti |
| 8 Eki | 32 (1) | +4.421 (+3.863) | +4.009 | +3.082 | +4.349 | geçti |
| 15 Eki | 39 (11) | +2.063 (+1.243) | +1.652 | +1.755 | +4.278 | geçti |
| 22 Eki | 14 (6) | +716 (+249) | +708 | +204 | +468 | geçti |
| 29 Eki | 16 (12) | −169 (−166) | −172 | −185 | +1.552 | kaldı |
| 5 Kas | 10 (5) | +40 (−167) | −57 | +1 | −443 | kaldı |
| 12 Kas | 6 (6) | 0 (işlem yok) | 0 | −218 | +249 | kaldı |
| 19 Kas | 9 (8) | −48 (0) | −41 | +606 | +76 | kaldı |
| 26 Kas | 11 (9) | +135 (−47) | +123 | +438 | +439 | kaldı |
| 3 Ara | 9 (6) | −232 (−190) | −239 | −232 | −306 | kaldı |
| 10 Ara | 11 (2) | **−636 (−701)** | −659 | −730 | −684 | **kaldı** |
| 17 Ara | 10 (5) | **+341 (−130)** | +218 | +255 | — | **kaldı** |
| 24 Ara | 6 (3) | **+217 (−35)** | +198 | +215 | — | **kaldı** |

**Eğilim (31 Aralık):** son 4 hafta (hepsi yeni karneden) −284 / −455 / +298 / +217 = toplam −$224, dördü de kaldı. Son iki hafta
artıda ama ikisi de tek coine bağlı (o işlem hariç −173 ve −35); 24 Ara haftasında 5x yok, seçim az (3 işlem). 31 Aralık'ta başlayan
hafta 7 Ocak karnesinde.
**Yeni model (10 tohum) geçmişi değiştirdi (beklenen, §4.16h):** aynı karnede ana yöntem 10 Eyl'den sırayla −940, −552, +347, +3.166,
+4.089, +1.763, +415, −134, +41, −64, −48, +135, −284, −455, +298, +217 = **+$7.994, 3/16** (24 Eyl ve 22 Eki +500'ün altına indi);
kötümser de 3/16, eski yöntem 5/16. Yukarıdaki tablonun eski satırları denetimdeki tek tohumlu modelden, olduğu gibi bırakıldı.
Adaylar, 24 Ara haftası (4 haftalık ölçütün 1. haftası): aday 1-5'in hepsi +76, kötümser +63 (4 işlem, frenler basmadı); V2'siz +217.
**Veri sağlığı:** DÜŞÜK işaretli gün yok, ama Fomo işlemi 25 Aralık'tan beri yarıya indi (günde ~10-12 bin → 5,4-6,5 bin). 29-30 Aralık
örneklerinde başka kontrat yok, yani o günlerde düşüş gerçek; üçüncü çift 30 Aralık akşamı başladı (§0).

¹ Kasa ilk günlerin kayıplarıyla bitiyor; sınırsız kasayla ana 10 Eyl −1.863, eski 17 Eyl −327. Zincirde satılabilir görünüp Fomo'da
kimsenin satmadığı kazananlar da çıkarılırsa ana yöntem 14 hafta +$2.018 (`DENETIM.md` §2).

### 4.16e Sonuçlar neden eksiye döndü (17 Aralık, kullanıcı sordu)

**Denetim (23 Aralık):** pazarın küçülmesi satılabilen 5x'lerde de aynı (5x'ten sonra Fomo'da satışı olan 5x coin haftada 538 →
1-8); V2/V3 seçimlerinin hepsi satılabilir, yani Aralık zararı gerçek rug. Aşağıdaki karne rakamları satış kontrolü olmadan.

**Kısa cevap: kazancın kaynağı olan 5x'ler pazarla birlikte bitti; 3 Aralık'tan beri üstüne bir V2 rug dalgası bindi. Sınavda iki
ölçüm hatası da bulunup düzeltildi; hiçbir haftanın geçti/kaldı sonucu değişmiyor.** (Seçimler aynı; 10 Eyl – 16 Ara.)

1. **Pazar (ana neden).** Yeni coinlere (ilk 24 saat) Fomo alımı haftada $186M → $0,6M. 5. alıcıya ulaşan coin 5.848 → 259;
   3 saatte 5x yapan **551 → 6** (oran %9,4 → %2,3), 2x yapan %30 → %15. Yöntem kaybeden işlemde ort. −$25…−60, 5x'te ort.
   +$125…+875 yazıyor: 5x gelmezse zarar kaçınılmaz. Son 3 haftanın 31 seçiminde 5x yok; aynı haftalarda bütün adaylarda
   21 tane 5x vardı, modelin puanı en yükseği yüzde 96 (Pons), çoğu yüzde 25-88 → hiçbiri Pons dışı seçime girmedi.
2. **V2 rug dalgası (yeni, 3 Aralık'tan beri).** Pons dışı adaylarda Uniswap V2 havuzlu coin haftada 1-3'ten 68'e, sonra **92'ye
   (222'nin %41'i)** çıktı. Havuzu 3 saat içinde boşaltılan: 3 Ara haftası %72 (medyan 69 dk), 10 Ara haftası **%96 (medyan
   29 dk)**; $7-20 binlik havuz ~$8'a iniyor (Burn olayıyla doğrulandı). Son iki haftanın 20 seçiminin 7'si bu tuzak, 7'si de boşaltıldı.
   Model havuz türünü görmüyor; aday sayısının son haftalarda artmış görünmesi de bundan.
3. **Model.** Sıralama gücü genel olarak duruyor (2x AUC 0,6-0,8; Pons dışı 3 Ara haftası 0,50), ama ihtimaller fazla iyimser:
   son iki haftada seçimlere ~%47-52 2x diyor, gerçekleşen %25-44. Eğitim verisi Eylül ağırlıklı.
4. **Sınavdaki ölçüm hataları — düzeltildi (17 Aralık, kullanıcı "ok").**
   a) Coinin küçük yan havuzunda tek işlem olunca "mekan değişti" denip pozisyon sıfır sayılıyordu (havuzu > $1.000 iken 12 seçim) →
      değerleme artık **ana havuzdan** (`after5x.main_venue`: o ana kadar en çok işlem gören havuz); curve'den mezun olan Pons
      coinde eski kural aynı.
   b) Uniswap V2/V3 havuzları okunmuyordu (51 seçim; derinlik tahmin, boşaltma görünmez) → `exit_truth.find_v23` havuzu fabrikadan
      bulur (WETH/USDG; V2 `0x8bceaa40…`, V3 `0x1f7d7550…`), fiyat + derinlik + çekilme okunur. Derinliği ölçülen seçim
      806 → 855 (862'nin). Kalan: iki küçük V3 fabrikası (V3 coinlerinin ~%4'ü) ve coinin kendi transfer vergisi okunmuyor.

| Hafta | Sabahki karne (ana) | **Düzeltilmiş** | V2 coinler hiç alınmasa |
|---|---|---|---|
| 5 Kas | −225 | −443 | −351 |
| 12 / 19 / 26 Kas | +249 / +76 / +439 | aynı | aynı |
| 3 Ara | −467 | **−306** | −116 |
| 10 Ara | −353 | **−684** | −221 |

Eski haftalar biraz yükseldi (en çok 15 Eki: +3.531 → +4.278), geçti/kaldı hiçbirinde değişmedi (ana 7/14, eski 10/14). 10 Ara
haftasında V2/V3'teki 7 seçimin 7'si de boşaltıldı (5 V2 + 2 V3; iki V3 havuzu aynı kalıp: aynı miktar likidite, 30 ve 89 dk sonra
hepsi çekilmiş). **"V2'siz" kuralı zararı azaltıyor, kâra çevirmiyor**; sonradan bakılarak bulundu, 9 seçime dayanıyor → aday: haftalık
karnede ayrı bölüm (`scorecard.py --no-v2`), ileri haftalarda izlenecek. Betikler ve tablolar: `veri` dalı `arastirma/2026-12-17/`
(oradaki `duzeltilmis_karne.py` ilk kaba hesaptır, V3 çekilmesini görmez; geçerli olan `arastirma/haftalik/karne_2026-12-17_duzeltilmis.txt`).

**Açık:** yeni coin pazarı bu boyuttayken haftada +$500 gerçekçi mi; V2 elemesi bota eklensin mi.

### 4.16f Zarara dönmeyen seçim arayışı (21-22 Aralık, kullanıcı: "kâr azalabilir ama zarara dönmemeli")

Aynı sınav, aynı seçimler; ek seçimler (en iyi %5-%15, Pons dışı) için zincir olayları + derinlik indirildi. Bütün kurallar **geriye
bakarak** bulundu (~300 kural, 20 fren ayarı) → ileri haftada sınanmadan bota girmez. Bu turun düzeltme öncesi tam metni (aday
rakamları, zarar anatomisi, stop-loss, sağlamlık, para yönetimi, frenler): `docs/ARSIV.md` "§4.16f (23 Aralık öncesi)"; o rakamlar
**şişik** (aşağıdaki düzeltme), yeniden ölçülmedi, karar dayanağı olmaz.

- **Karnedeki adaylar** (hepsi Pons dışı + sadece V4 havuzlu + en iyi %15, yan kural; `--only-v4 --anchor-from picks_top5.parquet`):
  aday 1 = bu kadar; aday 2 = likiditeyi coin kontratının kendisi eklediyse $25 (`lp_control.py`, `--ctrl-stake self=25`); aday 3 =
  bu coinler alınmaz (`self=0`); aday 4 = aday 2 + pazar freni (`--brake 20,0.4`: son satılan 20 seçimin %40'ı stake'in %80+'ını
  kaybettiyse yeni alış yok); aday 5 = aday 4 + zincir geneli fren (`--market-rug ... --market-rug-max 0.4`: son 24 saatte likidite
  alan V4 havuzlarının %40'ı ilk 3 saatte boşaltıldıysa yeni alış yok; bütün V4 havuzları 1 Eyl–21 Ara `veri` dalı `arastirma/zincir/`).
- **DÜZELTME (22 Aralık akşam, bağımsız kontrol `/mnt/project-files/dogrulama/iki_fren_dogrulama.md`):** sınav satılamayan coinleri
  satılmış sayıyordu ve 3 saat çıkışını son Fomo fiyatlarından okuyordu. Botun V4 satış simülasyonuyla (`scripts/sell_check.py`) 730
  seçimin 160'ı alışta satılamaz (Kas-Ara'da "self" 17/17). Şimdi `scorecard --sellable`: alışta satılamayan alınmaz, sonradan satılamayan
  kısım 0; çıkış havuzun kendi fiyatından. Düzeltilmiş, normal hesap, A (10 Eyl – 4 Kas) toplam | B haftalar (5 Kas…10 Ara) | 17-21 Ara:
  aday 1 +16.080 (2 zarar hf) | −42 −193 +294 −81 +333 −35 | −241; aday 2 ve 3 B'de aday 1 ile aynı (self coinlerin hepsi alışta
  satılamaz), A +10.877 / +9.234; aday 4 ve 5 A +9.769 (3 zarar hf) | 0 0 +205 −81 +333 −35 | −241. Kötümser B: aday 1 +113, aday 4-5
  +154. **Hiçbir adayda 14 hafta zararsız değil; Kas-Ara kârı ~$0-400.** Aday 2'nin bütün avantajı satılamayan coinlerdendi.
- **Nitel bulgular (düzeltmeden etkilenmeyen):** likiditeyi launchpad hook'u / başka launchpad kontratı tutan coinlerde rug ≈ %0;
  "kontratın kendisi" likiditeli coinler (ücret %0,25, hook yok, havuz ~$3-5 bin, her coinde yeni cüzdan) Eylül'ün görünen kazancıydı,
  Kas-Ara'da hepsi satılamaz. Kas-Ara zararlarının çoğu alıştan ~10 dk sonra uyarısız boşaltma (stop-loss bunu yakalayamaz).
  Geliştirici cüzdan geçmişi, kontrat kodu kümeleri, havuz derinliği eşiği, erken çıkış (15-120 dk), geç giriş ayırmıyor. Fomo verisinden
  piyasa geneli rug oranı ölçülemiyor (havuz çekilince Fomo işlemi sadece duruyor). Fren alınmayan seçimleri kâğıt üzerinde izlemeli,
  yoksa bir kez basınca açılmıyor.
- **Karar (kullanıcı, 22 Aralık, "her ikisi"):** (a) adaylar karnede; **bota alma ölçütü: 24 Aralık'tan 4 ileri hafta, kötümser dahil
  hiç zarar haftası yok**; o zamana kadar bota / canlıya dokunulmaz (28 Aralık: adaylar botta yazılı ama kapalı, §4.16i). (b) Model zaman sırasıyla yeniden eğitilip yan yana ölçüldü:
  28 gün penceresi, 14 gün yarı ömür, 5x etiketi, sadece Pons dışı — hiçbiri seçimi iyileştirmedi (şişik sınavla) → **model değiştirilmedi**.
  Satılabilirliği hesaba katan etiket 23 Aralık'ta denendi, iyileştirmedi (§4.16g).
- **Hedef yumuşadı (kullanıcı, 22 Aralık, aynı gün sonra):** zarar tamamen önlenemiyor, en aza indirilsin. Para yönetimi ve frenler
  (aday 4-5) bunun için denendi. Bota alma ölçütü yine "hiç zarar haftası yok"; değişsin mi konuşulmadı (§0).

### 4.16g "2x ve satılabilir" etiketi (23 Aralık, kullanıcı "ok")
- **Etiket:** 2x (iki ardışık alım) **ve** 2x anından sonra en az bir Fomo satışı; ikisi de eğitim günü başlamadan bilinen (sızıntı yok).
  Aynı 20 kriter ve ayarlar, 10 Eylül'den walk-forward, en iyi %5. Betikler ve çıktılar `/mnt/project-files/denetim/etiket/`.
- 2x'lerin %95'inde sonradan Fomo satışı var: etiket az değişiyor, seçim çok. Pons dışı seçim 387 → 230; alışta satılamayan
  118 (%30) → 16 (%7).
- **Düzeltilmiş sınav** (ölçülen derinlik + ücret + satış kontrolü, aynı hafta sınırları; sınırsız kasa, parantezde 29 Ekim'den):

| | Eski etiket (bugünkü model) | Yeni etiket |
|---|---|---|
| Ana yöntem (Pons dışı + yan kural) | +9.526 (−820), geçen 5, zarar haftası 6 | +2.539 (−1.124), geçen 4, zarar 8 |
| Ana yöntem kötümser | +7.471 (−1.017) | +1.268 (−1.221) |
| Eski yöntem (hepsi, 5x) | +16.846 (−184), geçen 7/14 | +6.161 (−981), geçen 5/14 |
| İşlem başı (5x kuralı) Pons dışı / Pons | +$25 / +$21 | +$6 / +$8 |

- **Neden:** yeni model Pons dışında daha temiz ama daha az Pons dışı coin seçiyor (alınan Pons dışı seçimde 3 saatte 5x 50 → 27),
  yerine daha zayıf Pons coinleri alıyor (490 → 622 işlem).
- **İkinci göz:** (1) zincirsiz ölçü, 4 farklı tohum (3 saatte 5x ve sonrasında Fomo satışı): iki etiket aynı, ~%14 (Pons dışı %8-11 ↔
  %11-13, Pons %17-18 ↔ %14-15). Yeni etiket daha iyi değil; sınavdaki farkın bir kısmı modelin kendi rastgeleliği olabilir.
  (2) Rastgelelik: HistGradientBoosting 10 bin satırdan sonra erken durdurma açıyor ve %10 doğrulama payını rastgele seçiyor; sadece
  tohum değişince seçimlerin %25'i değişiyor. Erken durdurma kapalıyken aynı veri aynı seçimi veriyor, ama satırların %0,2'si
  çıkınca yine %19'u değişiyor (en iyi %5 sınırı hassas). Karneden karneye kaymanın asıl nedenleri §4.16h'de. Tek çalıştırmalık
  model karşılaştırmaları bu yüzden zayıf.
- **Karar:** model değişmedi.

### 4.16h Aynı veriyle aynı sonuç (25 Aralık, kullanıcı: "aynı verilerle aynı sonuçları almamız gerekli")
- **Belirti:** 17, 23 ve 24 Aralık karnelerinde aynı geçmiş günlerin seçimlerinin %6-12'si farklıydı (Eylül'den itibaren her ayda).
  Seçilen coinlerin kriter değerleri aynıydı, model puanları farklıydı. Kriter adımı (`winner_study`) aynı veriyle iki kez: birebir aynı.
- **Hatalar (düzeltildi, 31 Aralık karnesinden geçerli):**
  1. *Sıralama:* `profit_study.py` satırları zamana göre kararsız sıralıyordu. Aynı saniyedeki satırların sırası veri büyüyünce
     değişiyor, erken durdurmanın doğrulama payı ve toplamlar da onunla. Aynı veritabanında veri 16 Aralık'ta kesilince 10 Eyl – 14 Ara
     seçimlerinin %6'sı değişiyordu; kararlı sıralamayla (zaman, sonra coin; `rise_study.ordered`) birebir aynı. `scorecard.py` ve
     `pool_depth.py` de kararlı; karne karışık sıralı girdiyle de birebir aynı.
  2. *Arz (FDV):* `fomo_supply.py` eksik arzları her karnede "şimdiki" değerle okuyordu, sonuç saklanmıyordu. Eki-Ara coinlerinin %8'inde
     arz sonradan değişmiş (bazısında dev basım): hem çalıştırmadan çalıştırmaya değişiyordu hem gelecek bilgisiydi. Artık coinin ilk
     Fomo alım bloğundaki değer okunuyor ve `supply_keep.py` ile veri dalında saklanıyor (eski değer hiç değişmez). Eylül arzları
     Ekim'de okunmuştu: %2,8'i farklı, çoğu %2'den az (olduğu gibi bırakıldı).
  3. *Lansman zamanı:* verinin başından önceki 116 bin lansmanın zamanı bütün işlemlere uydurulan bir doğruyla tahmin ediliyordu:
     4-10 saat hatalı ve her yeni günle ~1 saat kayıyordu (82 satırın lansman yaşı). Artık gerçek blok zamanlarıyla (`pons_launches.py`).
  Kalan küçük şeyler: zincirden ilk indirmede (olay, derinlik, satış kontrolü) ağ hatası o anki sonucu etkileyebilir, sonra saklanıp
  tekrar kullanılıyor; derinliği ölçülemeyen seçime seçimlerin medyanı konuyor (kuruş düzeyinde diğer seçimlere bağlı).
- **Düzeltmenin etkisi** (aynı veri, 22 Ara'ya kadar; ana yöntem, sınırsız kasa): +9.526 → +9.840, 29 Ekim'den −820 → −721; seçimlerin
  %12'si değişti, bazı haftalar ±$1.000 oynadı (24 Eyl +914 → +1.686, 22 Eki +1.509 → +398).
- **Hassasiyet** (ayrı test, kullanıcı "1 evet"; karnedeki model değişmedi): sonuç artık tekrarlanabilir ama tek bir rastgele tohuma
  bağlı (erken durdurma %10 doğrulama payını tohumla seçiyor). Aynı veri, aynı yöntem, ana yöntem sınırsız kasa:

| Model | 14 hafta | 29 Eki'den | 24 Eyl haftası |
|---|---|---|---|
| Bugünkü, tohum 0 | +9.840 | −721 | +1.686 |
| Bugünkü, tohum 1 | +5.650 | −1.391 | −197 |
| 5 tohum ortalaması (0-4) | +7.674 | −982 | +952 |
| 5 tohum ortalaması (5-9) | +6.002 | −1.031 | −52 |

  Zincirsiz ölçüde tohum değişince seçimlerin %25'i, verinin %0,2'si eksilince %27'si değişiyor; erken durdurması kapalı model tohumdan
  bağımsız ama %0,2 eksik veriyle %20'si; 5 tohum ortalamasında %11-14. Satılabilen 5x oranı hepsinde ~%14. Neden: en iyi %5 sınırındaki
  coinler küçük farkla yer değiştiriyor ve karne birkaç büyük 5x'e bağlı (tohum 0'ın tek başına seçtiği 72 işlem +$2.938, içinde
  $400-800'lük beş kazanç; tohum 1'inkiler −$1.248).
- **10 tohum testi (28 Aralık, kullanıcı "önce 10 tohumu dene"):** her model 3 ayrı tohum grubuyla, aynı veri, düzeltilmiş sınav:

| Model | Gruplar arası ortak seçim | Ana yöntem: aynı haftanın farkı (ort / en büyük) | Ana 14 hafta | Eski yöntem: hafta farkı ort | Eski 14 hafta |
|---|---|---|---|---|---|
| Tek tohum (bugünkü) | %77 | $514 / $1.883 | +5.650 … +9.840 | $732 | +12.657 … +14.390 |
| 5 tohum ortalaması | %89 | $275 / $1.004 | +6.002 … +7.674 | $349 | +11.861 … +14.339 |
| 10 tohum ortalaması | %92 | $222 / $743 | +6.412 … +7.545 | $413 | +11.833 … +15.008 |

  Satılabilen 5x oranı hepsinde ~%14; 10 tohumda %0,2 eksik veriyle ortak seçim %89 (tek tohumda %73). Ortalama almak tek tohuma
  göre farkı yarıya indiriyor; 5 ile 10 arasındaki fark 3 grupla ölçülemeyecek kadar küçük (eski yöntemde 10 tohum daha iyi değil).
  Kalan fark sınırdaki ~%8 seçimden: içlerinde birkaç büyük 5x olunca hafta yine yüzlerce dolar oynuyor (eski yöntemde 10 tohumun
  iki grubunun farklı 60'ar işlemi −$90 ↔ +$3.087). Bu gürültü seçim sınırından geliyor, tohumla tamamen gitmiyor.
- **Sonuç:** "29 Ekim'den beri zarar" her tohumda geçerli. Eylül-Ekim kârının büyüklüğü ve tek tek haftalar ±$1-2 bin belirsiz;
  yöntem karşılaştırmalarında bundan küçük fark gürültü. **Karar (kullanıcı, 28 Aralık): karnenin 2x modeli 10 tohumun ortalaması**
  (`profit_study.SeedMean`; aynı veride testteki 10 tohum seçimiyle birebir aynı). Diğer modeller değişmedi; bot aynı gün 10 tohumlu
  modele geçti (§4.16i). İlk karne 31 Aralık: 10 Eyl'den 16 hafta +$7.994, 3/16 (§4.16c). Betikler ve
  karneler `/mnt/project-files/denetim/tekrar/`.

### 4.16i Bot karneyle aynı ölçüde (28 Aralık, kullanıcı: "her şeyi düzeltelim, hazır olsun")
- **Farklar (düzeltildi):** botun modeli 4 Kasım'dan kalma tek tohumdu; seçim eşiği iki günlük sıralama yerine hep sabit başlangıç
  eşiğiydi (48 saatte 300 coin artık hiç olmuyor); ilk alıcı defterinde botun kör olduğu 26 Eki – 10 Kas yoktu (745 coin); `/karne` satış kontrolü yapmıyor, çıkışı Fomo medyanından alıyor, havuz ücreti ve
  zincir derinliğini saymıyordu; arz "şimdiki", lansman zamanı blok hızı tahminiydi; canlı eleme V2/V3 satışını denemiyordu.
- **Yeni dosyalar:** `exam.py` (sınavın hesapları, numpy'siz), `picks.py` (seçimlerin alış ve satış adımı, 8 yöntem, frenler),
  `chainwatch.py` (zincir geneli rug oranı: dakikada bir V4 logu; 27 saat kesintisiz izlemeden önce oran "bilinmiyor", boşluk rug yok
  sayılmaz), `model_update.py` (yeni model: içindeki deneme satırları ve ağaç yapısı doğrulanmadan kullanılmaz; bozuksa ya da
  inmezse eskisi kalır ve Telegram'a yazar).
- **Kontrol (gerçek veri):** 43 geçmiş seçimde (V4, V2/V3, Pons, 5x yapan, satılamayan) havuz, likidite sahibi, satış sonucu ve 74 net
  kâr/zarar rakamının hepsi karneyle aynı (fark < $0,5). Zincir geneli rug oranı 20-21 Aralık'ta karneninkiyle aynı (fark ≤ 0,0005).
  Seçim: haftada bir yenilenen model + iki günlük sıralama, karnenin (her gün yeniden eğitilen) en iyi %5'inin %86'sını, en iyi
  %15'inin %95'ini seçiyor (21 Kas – 27 Ara); kalan fark sınırdaki coinler.
- **Kalan farklar:** botun haftalık rakamı bu yüzden Perşembe karnesinden biraz ayrılır, **esas olan Perşembe karnesidir**. Pazar freni
  botta satılan 20 seçim birikene kadar, zincir freni ilk 27 saat çalışmaz. Betikler `/mnt/project-files/denetim/bot/`.

### 4.16j Satılamayanları sıralamadan önce elemek (31 Aralık, kullanıcı "ok")
- **Soru:** bugün önce en iyi %5 seçiliyor, alışta satılamayan sonra eleniyor ve yeri boş kalıyor. Satılamayanlar sıralamadan **önce**
  çıkarılsa, yerlerine sıradaki satılabilir coinler girse ana yöntem iyileşir mi? Ayrı geriye dönük test; bot, karne ve adaylar değişmedi.
- **Nasıl:** en iyi %5 sınırı önceki 2 günün puanlarından çıkıyor. O penceredeki coinlerden kendi alışında satılamaz çıkanlar en alta
  kondu (alış anları gün başlamadan önce: gelecek bilgisi yok). Slot sayısı aynı (pencerenin %5'i), sınır sıradaki satılabilir coinlere
  iniyor. Aynı veri, 10 tohumlu model (31 Aralık karnesinin 874 seçimiyle birebir), `--sellable`, havuzdan çıkış, aynı hafta sınırları.
  Sınırın altından yeni giren 61 coin zincirde satış kontrolünden geçirildi (Pons dışı, kontrol edilmemiş olanlar). Yeni sıralama
  ikinci, bağımsız bir kodla da hesaplandı: aynı 1.023 seçim.
- **Sonuç** (Pons dışı + yan kural, kasalı; seçim 380 → 462, eklenen 82'nin 30'u da alışta satılamaz, alınan 266 → 318):

| | Bugünkü (31 Aralık karnesi) | Önce elemek |
|---|---|---|
| 16 hafta | +7.994, geçen 3/16, zarar haftası 7 | +6.803, geçen 5/16, zarar haftası 9 |
| 29 Ekim'den (9 hafta) | −294 | −1.655 |
| En iyi işlem hariç (haftaların toplamı) | +3.829 (29 Eki'den −1.268) | +2.005 (−3.112) |
| Kötümser | +5.922, 3/16 (29 Eki'den −580) | +4.981, 5/16 (−2.049) |
| İşlem başı (5x kuralı), 5x oranı | +$18,9, %17 | +$13,1, %15 |

  Hafta hafta (kasalı): 24 Eyl +347 → +950 ve 22 Eki +415 → +547 geçmeye döndü; 17 Eyl −552 → −937, 15 Eki +1.763 → +1.583, 29 Eki
  −134 → −691, 5 Kas +41 → −1, 12 Kas −64 → −138, 26 Kas +135 → −122, 3 Ara −284 → −333, 10 Ara −455 → −786, 17 Ara +298 → +244.
  Kalan 5 hafta aynı ya da ±$5.
- **Neden:** sınırın hemen altındaki satılabilir coinler zayıf. Eklenen 52 işlem (sınırsız kasa) −$604: 29 Ekim'den önce +$757, sonra
  −$1.361. 29 Ekim'den sonraki 33 işlemin hiçbiri 5x yapmadı; 5'inin havuzu 3 saat içinde boşaltıldı, kalanı düştü (medyan −%42).
- **"Doğrulanamadı" (bilinmiyor) de elenince:** fark yok. Ana yöntemin 380 seçiminde de, yeni girenlerde de alışta "bilinmiyor" çıkan coin
  yok (kontrol edilen 881 coinde sadece 3, hepsi en iyi %5'in dışında).
- **Karar:** yöntem değişmedi. Sorun satılamayan coin değil (zaten eleniyor); bu pazarda sıradaki satılabilir coinler de kaybettiriyor.
  Betikler, karneler, tablo: `/mnt/project-files/denetim/onceleme/`.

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
`etiket/` §4.16g, `tekrar/` §4.16h, `bot/` §4.16i).

**Arşiv:** `veri` dalı. Kökte günlük parquet (1 Eylül – 10 Kasım tam), sonrası `robinhood/<gün>/` (bottan her gece, sunucunun `.env`'indeki `VERI_GITHUB_TOKEN` ile; 29 Aralık'ta yenilendi). İşlenmiş dosyalar
`arastirma/<gün>/` ve `arastirma/haftalik/` (içerik `arastirma/README.md`). `solana/` ve `bnb/` eski, artık büyümüyor.
Ortamı kurma: yukarıda "Araştırma ortamını kurmak". Elle yeni gün: `fomo_download.py <gün> yeni.db` → `data_merge.py yeni.db fomo.db`
→ `data_export.py fomo.db <veri klasörü>` → veri dalına commit/push.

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
| Araştırma (3. adım) | `profit_study.py` | Modeli işlemin net getirisiyle eğitir; 2x / kâr>0 / getiri modelleri hafta hafta |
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
