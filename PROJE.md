# Fomo Coin Tarayıcı — Proje Belgesi

Son güncelleme: 22 Aralık 2026 (belge kısaltıldı; son sınav 17 Aralık; aday kural §4.16f). Projenin güncel tek özeti: amaç, durum, geçerli bulgular,
sıradaki işler. Eski ayrıntılar **`docs/ARSIV.md`**'de, aynı § numaralarıyla; yeni oturumda okunması gerekmez.

**Bu belgeyi kısa tut:** eskiyen durum ve haftalık notlar arşive taşınır, burada bir satırlık sonuç kalır. Biten iş §0'dan silinir.

## Yeni sohbete devir — yeni oturum ÖNCE BUNU okusun

### Projenin amacı (kullanıcı, 10 Kasım — eski hedeflerin yerine)
**"Amacım test yapmak: kârlı bir yöntem bulabilir miyiz. Bot, kurulum ve canlıya geçiş ikincil. Önce testte tatmin edici
sonuç, sonra canlı."** Gerçek parayla deneme önerilmez. Bot şimdilik sadece veri toplayıcı; yeni bot özelliği yapılmaz.

### Test ölçütü (her yöntem bununla ölçülür: `scripts/scorecard.py`)
Haftalık kasa **$1.000**, işlem başı **$100**, alış gecikmesi **10 sn** (ileride otomatik işlem düşünülüyor; kullanıcının
tepki süresi etken değil), masraflar dahil, modelin görmediği haftalar. **Geçme: haftada en az +$500 net.** (Eski "haftada
kasa 2x" hedefi kalktı.) Yanında gösterilenler: en iyi işlem hariç kâr; kötümser koşul (`--depth-scale 0.5 --delay 30`).

### Nerede duruyoruz
- **Ana yöntem (kullanıcı, 11 Kasım):** 5. Fomo alıcısında 2x modelinin en iyi %5'i, **sadece Pons dışı** coinler + **yan kural**
  (5x'te yarısını sat, kalanını 10 dk sonra; 5x gelmezse 3 saatte hepsini). Eski yöntem (hepsi, 5x'te sat) sadece kıyas için.
- **Son sınav (17 Aralık, §4.16c):** 10 – 16 Ara haftası **−$684, KALDI** (11 seçim). Son 4 hafta 0/4 (+76, +439, −306, −684);
  5 Kasım'dan beri 6 haftanın hiçbiri geçmedi. Tam haftalar: ana 7/14 ↔ eski yöntem 10/14.
- **Neden (§4.16e):** 5x yapan coinler pazarla birlikte bitti (haftada 551 → 6); 3 Aralık'tan beri üstüne Uniswap V2 rug dalgası bindi.
- **Aday (22 Aralık, §4.16f):** Pons dışı + sadece V4 + en iyi %15 karnede izleniyor; rug kalıplarını elemek zarar haftalarını bitirmedi.
- **Bot:** veri topluyor ve kâğıt test yapıyor; `/canli` kapalı. Yeni bot özelliği yapılmaz (amaç test).
- **Haftalık görev:** Perşembe 08:53 İstanbul, `trig_01FWthyECauW2xYUgpiRz1u5` → `PUSH=1 bash scripts/weekly_exam.sh` → §4.16c
  tablosu ve bu bölüm güncellenir.
- **Denetim (10 Kasım):** `DENETIM.md`, neyi yanlış yaptık, neyi atladık.

### Sıradaki işler
Açık işlerin tek listesi §0'dadır.

### Araştırma ortamını kurmak (yeni oturum)
- Hazır dosyalar: `veri` dalı `arastirma/2026-11-10/` (`winners.parquet`, `picks_top5.parquet` 802 seçim,
  `events_top5.jsonl.gz` zincir olayları). Kısmi klon (dal 3,7 GB, tamamını çekme):
  `git fetch --depth 1 --filter=blob:none origin veri` + `git sparse-checkout set --no-cone '/arastirma/' '/*.parquet' '/robinhood/' '/bnb/'`.
- İşlem veritabanı (`fomo.db`) depoda yok: parquet arşiv (`veri` kökü) **10 Kasım sonuna kadar tam** (11 Kasım: 3 Ekim – 10 Kasım
  zincirden yeniden indirildi), sonrası `robinhood/<gün>/` (bot 10 Kasım'dan beri yeni kontratı da görüyor). En kolayı
  `bash scripts/weekly_exam.sh` (fomo.db'yi kurar: `data_import` + `solana_import --chain robinhood` + `fomo_supply` +
  `pons_launches`, ~8 dk; ardından sınavın tamamı). `winner_study.py` ~7 GB RAM ister.
- Karneyi yeniden üretmek: `python scripts/scorecard.py fomo.db picks_top5.parquet events_top5.jsonl.gz`
  (`--fetch` eksik olayları indirir; `--bank`, `--stake`, `--delay`, `--depth-scale`, `--top`).
- Venv: `numpy pandas pyarrow scikit-learn` + `requirements-dev.txt`. Testler: 131.

### Çalışma kuralları
`CLAUDE.md`'dedir. Ölçüm kuralları §6. Her yeni yöntem önce `scorecard.py` ile ölçülür, geçti/kaldı diye raporlanır.

## 0. Açık işler (kullanıcı kuralı, 3 Ekim: hiçbir iş atlanmaz)

Konuşulan bir iş bitmeden yeni işe geçilmez. "Şimdilik geç" denirse **ertelendi** olarak kalır ve uygun anda hatırlatılır. Biten
işin satırı silinir, sonucu ilgili bölüme yazılır. Kodda geçen eski numaralar (A1-A10, B1-B8, D1-D12) `docs/ARSIV.md` §0'dadır.

| İş | Durum |
|---|---|
| Haftada +$500 hedefi bu küçülen pazarda gerçekçi mi (§4.16e) | **kullanıcıyla konuşulacak** |
| Aday "Pons dışı + sadece V4 + en iyi %15" (§4.16f): 24 Aralık'tan 4 ileri hafta, kötümser dahil hiç zarar haftası yoksa bota alınması önerilir | izleniyor (haftalık karnede) |
| Aday 2 ("kontratın kendisi" likiditeli coinlere $25), aday 2 + pazar freni, aday 2 + iki fren ve aday 3 (bu coinler alınmaz), §4.16f: aynı ölçütle | izleniyor (haftalık karnede) |
| "V2'siz" aday kuralı (`scorecard.py --no-v2`): ileri haftalarda izle; bota eklemek ayrı karar | izleniyor (haftalık karnede) |
| Geçmiş haftaların sonucu çalıştırmadan çalıştırmaya biraz değişiyor (§4.16c) | açık soru, incelenmedi |
| Depo herkese açık (sunucu IP'si ve strateji içinde): gizli yapılsın mı. Gizli olursa sunucunun güncelleme ve veri gönderimi için token ayarı gerekir | kullanıcı kararı bekliyor |
| K3: `VERI_GITHUB_TOKEN` ~1 Ocak'ta doluyor, yenilenmezse gece veri gönderimi durur | **Aralık sonunda hatırlat** |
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

- 5. Fomo alıcısına ulaşan her yeni coin 20 kriterle puanlanır, son 2 günün en iyi %5'i seçilir (`paper.TOP`), sanal işlem açılır.
  Para harcanmaz. Pons seçimleri kâğıt testte kalır ama bildirilmez.
- Ana model `paper_model.json`; holder modeli (`paper_model_h.json`) yanında puanlar. İkisi de 4 Kasım'a kadarki veriyle eğitildi,
  artık haftalık eğitilmiyor.
- `/karne`: ana yöntem üstte, tüm seçimler / 5x / eski kural altta. `/canli` ve eski akış bildirimleri kapalı.
- Kör bot alarmı (`watchdog.py`): 30 dk işlem yoksa ya da işlem sayısı birden düşerse Telegram'a yazar.
- pump.fun ve BNB toplayıcıları kapalı. Ayrıntı ve eski sürümler: `docs/ARSIV.md` §3.

## 4. Bulgular

Her satır bölümün sonucudur; ayrıntı `docs/ARSIV.md`'de aynı numarayla. Aşağıda tam metni duranlar: §4.16c, §4.16e, §4.16f.

| § | Konu | Sonuç |
|---|---|---|
| 4 (giriş) | İlk araştırma (17-28 Eylül) | Fiyat ölçüsü sonradan hatalı bulundu; sadece yön gösterir |
| 4.1 | Güvenlik ölçümü | 7.714 coinde tuzak %3,6; Pons değilse %7,6, Pons ise %1,8 |
| 4.2 | Yükseliş ölçümü | 2x'e medyan 17 dk; hızlı, büyük alımlı ve genç coin daha iyi |
| 4.3 | Geniş veri (10 Eyl – 1 Eki) | En iyi %2'de 2x %55; pazar o zamandan soğuyor |
| 4.4 | Farklı açılar | Bildirim anı 5. alıcı ve 20 kriter buradan |
| 4.4b | Çıkış kuralları taraması | Sessizleşmiş coini son Fomo fiyatından satma varsayımı **sahte kâr** üretiyordu |
| 4.4c | Gerçek çıkış değeri | Seçimlerin ~%20'sinde likidite çekilmiş; en iyi kural 5x'te hepsini satmak |
| 4.5, 4.5b | Solana, BNB, Base fizibilitesi | Teknik olarak okunabiliyor; Base ertelendi |
| 4.5c-4.5e | pump.fun | **Kârsız, bırakıldı (10 Kasım):** 11 günlük ileri testte 105 işlem, işlem başı 1,002x |
| 4.6 | Taze gün testi, holder kriterleri | 2x oranı araştırmayla tutarlı (11 seçim, küçük örnek) |
| 4.7 | Kâğıt test (3-8 Ekim) | Karne sınavla tutarlı; eski satış kuralı zararda |
| 4.8 | Riskli seçimleri elemek | 5x kuralında zararlıydı (kasa 3,12x → 1,65-1,77x/hafta); V2 rug dalgasından önceki veri |
| 4.9 | Tüm-pazar kriterleri | Belirgin iyileşme yok, kapatıldı |
| 4.10 | 5x'ten sonra satış | 10 dk tutmak Eylül'de belirgin, Ekim'de az iyi → yan kural |
| 4.11 | Hız ve seçim payı | 5x'i Fomo'dan izlemek yeterli (fark ~1 sn); %10 payı yarım kaldı |
| 4.12-4.15 | Haftalık sınav + eğitim (15 Eki – 5 Kas) | Holder modeli beş haftada ana modeli geçmedi; Fomo 26 Ekim'de kontrat değiştirdi (§4.14) |
| 4.16 | Standart sınavın ilk karnesi | Eski yöntem 8 tam haftanın 7'sini geçti; kâr pazarla küçülüyor |
| 4.16b | Zincirden derinlik ve ücret | Gerçek derinlik tahminin 3,75 katı; sonuç yine 7/8 |
| 4.16d | Aday yöntemler | Pons dışı + yan kural 7/8, kötümserde de 7/8 → ana yöntem; 15 dk riskli kuralı zararlı; %10 pay kararsız |
| 4.17 | BNB | Gerçek derinlikle kendi modeli 1/2 hafta, Robinhood modeli 0/3 → **bırakıldı (11 Kasım)** |

### 4.16c Haftalık sınav (11 Kasım, devir iş 3)

Her Perşembe görev `PUSH=1 bash scripts/weekly_exam.sh` çalıştırır (~1 saat; zincir RPC'si gerekir): `veri` dalından fomo.db
(parquet arşivi + `robinhood/` günleri) → son 14 günün günlük işlem sayısı (birden düşüş = bot kör) → `winner_study` (3 Eylül'den)
→ `profit_study` (10 Eylül'den walk-forward, 5. alıcı, 2x modeli, en iyi %5) → `scorecard --fetch` → `pool_depth --reuse` →
karne (başlık varyantı: ölçülen derinlik + havuz ücreti, V4 taban %1,48; kötümser: derinlik ×0,5, 30 sn). Kalıcı dosyalar
`veri` dalında `arastirma/haftalik/` (seçimler, zincir olayları, derinlik; her hafta üzerine yazılır) + `karne_<gün>.txt`.
Hafta sınırları ilk seçimden (10 Eylül, Perşembe) 7'şer gün. Model her gün kendinden önceki günlerle eğitildiği için
(random_state=0) geçmiş haftaların seçimleri aynı veriyle değişmez; yeni hafta tabloya eklenir.
**Düzeltme (12 Kasım):** geçmiş haftaların seçimleri pratikte biraz değişiyor; nedeni incelenmedi (§0).

Ana yöntem tablosu (17 Aralık'ta düzeltilmiş ölçümle; haftalık eski notlar arşivde).
Tablodan önceki 5 tam haftanın (10 Eylül – 14 Ekim) 5'i de geçti → toplam 7/14:

| Hafta | Pons dışı seçim | **Ana: Pons dışı + yan** (en iyi hariç) | Ana kötümser | Eski yöntem (hepsi, 5x) | Sonuç (ana) |
|---|---|---|---|---|---|
| 15 Eki | 39 | +4.278 (+3.458) | +3.551 | +3.598 | geçti |
| 22 Eki | 14 | +468 (0) | +417 | +25 | kaldı |
| 29 Eki | 16 | +1.552 (+938) | +1.304 | +1.096 | geçti |
| 5 Kas | 10 | −443 (−650) | −540 | −441 | kaldı |
| 12 Kas | 6 | +249 (+122) | +198 | +569 | kaldı |
| 19 Kas | 9 | +76 (−51) | +56 | +967 | kaldı |
| 26 Kas | 11 | +439 (+302) | +417 | +729 | kaldı |
| 3 Ara | 9 | −306 (−393) | −323 | −306 | kaldı |
| 10 Ara | 11 | **−684 (−770)** | −708 | −773 | **kaldı** |
| 17 Ara (yarım) | — | veri 16 Aralık sonuna kadar → bu haftanın günü yok | | | — |

### 4.16e Sonuçlar neden eksiye döndü (17 Aralık, kullanıcı sordu)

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

Aynı sınav, aynı seçimler; ek seçimler (en iyi %5-%15, Pons dışı) için zincir olayları + derinlik indirildi. Bütün kurallar
**geriye bakarak** bulundu → ileri haftada sınanmadan bota girmez.

- **Sadece V4 havuzlu coin** (V2 / V3 / ölçülemeyen dışarıda): en iyi %5'te son 5 hafta −225 → +627 (3 Ara −116, 10 Ara −21).
  V3 Eylül-Ekim'de de zararlıydı (işlem başı −$35).
- **Sadece V4 + en iyi %15 (aday, karnede):** 22 Eki – 10 Ara yan kuralla +490, +1.583, **−535 (5 Kas)**, +247, +444, +228, +126,
  +156; kötümser koşulda da son 5 hafta artı. 3 Ara'nın artısı tek işleme bağlı (en iyi hariç −592). Hiçbir hafta +$500'e yakın değil.
  Haftalık sonuç hafta sınırına duyarlı: sınırı ~5 saat kaydırınca aynı işlemler +219 / +523 / +228 / +88 / +194 ve 5 Kas −587 veriyor
  → aday karne ana karnenin haftalarıyla (`--anchor-from picks_top5.parquet`).
- **Tam backtest (22 Aralık, kullanıcı "kârlı mıyız"):** 10 Eyl – 21 Eki (kural seçiminde kullanılmadı): 6 haftanın 5'i geçti (+14.251,
  −927, +4.405, +2.751, +5.116, +5.731; 17 Eyl'de kasa erken bitti: 140 seçimin 112'sine para yetmedi, sınırsız kasayla +19.611),
  işlem başı +$91. 22 Eki – 16 Ara (kural bunlara bakılarak seçildi): 8 hafta toplam +2.737, işlem başı +$17 (kötümser +$12);
  **her hafta en iyi 3 işlemi çıkınca zararda**; hafta sınırı 6 saatlik adımlarla 28 kez kaydırılınca her seferinde 1-3 zarar
  haftası çıkıyor (kötümserde de). → Bugün: çok az kârlı, birkaç işleme bağlı, +$500 ve "hiç zarar haftası" hedefi tutmuyor.
- **Zararlı işlemlerin anatomisi + kurallar (22 Aralık, kullanıcı):** aday kural, A = 10 Eyl – 4 Kas (kural kurma), B = 5 Kas –
  16 Ara (dokunulmadı). Zarar payı A / B: havuz bir anda boşaltıldı %41 / **%65** (B'de alıştan medyan 10,5 dk sonra; boşaltmadan
  önce %30+ düşen sadece %4 → stop çalışmaz), yavaş eridi %45 / %16, yerinde saydı (ücret + kayma) %14 / %17.
  **Stop-loss** (%20-70, tetikten 10 sn sonra o anki zincir değeri, derinlik √fiyat, havuz ücreti; arada boşaltılırsa 0): A'da hepsi
  kârı düşürüyor (ör. %30: kurtardığı +5.566, kestiği −8.352), B'de ±$100 → yok. **Alış öncesi tek kriterli eleme:** A'da 276 kural
  denendi, en iyi 5'i B'de zararı azaltmıyor. **Rug modeli** (A'daki boşaltılanlarla eğitildi): AUC A 0,70 (çapraz) / B 0,80, ama A'da
  hiçbir eşik kâr getirmiyor (rug'lar ve 5x'ler aynı coinler); A'da seçilen eşik (0,80) B'de +665 → +1.219 yapıyor, 5 Kas yine −235.
  Denenen toplam ~294 kural. Likiditenin kısmen çekilmesine bağlı çıkış ölçülemedi (olay verisi sadece %80+ çekilmeyi işaretliyor).
- **Rug'u en aza indirmek (22 Aralık, kullanıcı):** (B dönemi artık dokunulmamış sayılmaz; asıl sınav ileri haftalar.) 730 V4 seçiminde
  likiditeyi kim ekliyor / kimde (ModifyLiquidity sender, PositionManager NFT sahibi alış anında; zincirden): **launchpad hook'u /
  başka launchpad kontratı → rug A %0-3, B %0** (işlem başı +$29…+49); PM NFT'si başka adreste (kilit) rug %5 / %0; **kontratın
  kendisi** rug A %33 (ama 5x %65, işlem başı +$402) / B **%82** (−$60); PM NFT'si ekleyen cüzdanda rug %44 / %18. Kontrat kodu
  kümeleri ek bilgi vermiyor. Sadece kilitli likidite: rug ~0 ama kâr küçük, B'de 3 küçük zarar haftası (ücret/kayma). Geç giriş
  (5-30 dk bekle, havuzu duranı al): A'da kârı yok ediyor (5x'ler erken), B'de azaltıyor. **Tutar küçültme:** "kontratın kendisi"
  coinlerine $25: A +53.937 → +22.299 (zarar haftası 0), B +665 → +1.435, haftalar −160 +212 +648 +303 +201 +231 (yaklaşık, kâr
  tutarla orantılı sayıldı). Bu turda 15 kural denendi.
- **Karneye iki aday daha (22 Aralık):** `scripts/lp_control.py` (likidite kimde, sadece alış anına kadarki olaylar) + `scorecard.py
  --ctrl ... --ctrl-stake`. **Aday 2:** "kontratın kendisi" coinlerine $25 — kesin hesap (kasa kuralıyla): A 8 haftanın 8'i artı
  (+21.793, tabanın %40'ı), B −160 +212 +648 +303 +201 +231; kötümser B −259 … +575; B'de hafta başı en iyi 3 hariç
  −370 −272 +37 −64 −656 +24. **Aday 3:** bu coinler hiç alınmaz — A'da 3 zarar haftası (−946, −933, −420), B −35 +200 +717 +328
  +226 +256. İkisi de bu dönemlere bakılarak seçildi; ölçüt aynı (24 Aralık'tan 4 ileri hafta, kötümser dahil zarar haftası yok).
- **Sağlamlık (22 Aralık, kurallar sabit, B = 5 Kas–16 Ara, sınırsız kasa):** günleri yeniden örnekleyerek zarar haftası olasılığı /
  4 haftayı zararsız geçme: mevcut aday %42 / %12, aday 2 %26 / %30, aday 3 %21 / %38 (kötümser: %46/%8, %31/%23, %25/%31).
  28 hafta başlangıcından B'de hiç zararsız olan: 4, 5, 7. Eşik %15 yerine %12 veya %10 olunca üç adayda da 3 Aralık eksi
  (%15 seçimi kırılgan). $10/$50 da benzer. Hiç bakılmamış 17–21 Aralık (yarım hafta, 13 işlem, "self" yok): üçü de −13,
  kötümser −81. 1 Eylül öncesi veri yok.
- **Zararı küçültme / para yönetimi (22 Aralık, seçim sabit):** hafta freni ($100-300), gün freni ($50-100), aynı anda en çok
  3-5 pozisyon, 2x'te 1/3 veya yarısını satma: hiçbiri aynı yatırımla düz küçük bahisten iyi değil (2x satışı rug'dan önce
  gelmiyor, kârı kesiyor). İşe yarayan tek şey **pazar freni** (`scorecard --brake 20,0.4`): son satılan 20 seçimin (alınmayanlar
  dahil, sonuç zincirde açık) %40'ı stake'in %80+'ını kaybettiyse yeni alış yok. Aday 2 + fren: B 0 zarar haftası (+1.439;
  kötümser +1.235), düz %81 bahis +1.167 / −130; A +20.303 (taban +21.793) ama 1 Ekim −331 yeni zarar haftası. 12 ayardan
  seçildi (5'li pencere kötü, 15-20 / %40 iyi): geriye bakış. Karneye 4. aday olarak eklendi; 17-21 Aralık'ta fren devreye girmedi.
- **Genel piyasa freni (22 Aralık, 8 + 6 ayar):** Fomo verisinden piyasa geneli rug oranı ölçülemiyor (havuz çekilince Fomo işlemi
  sadece duruyor; Kas-Ara "çöküş" ~%0 görünürken bizim seçimler %82 rug). Yeni coin sayısı ve piyasa 2x oranı freni işe yaramadı,
  ETH 7 gün ≤ −%10 zarar. ETH 24 sa ≤ −%5 (Binance saatlik): aday 2 + bizim fren ile B +1.439 → +1.583 (kötümser +1.235 → +1.387),
  zarar haftası yine 0; −%3/−%7 benzer; sadece ~25 işlem atlıyor (şans payı). 1 Ekim −331'i hiçbiri önlemiyor (onu bizim fren
  yapıyor); 5 Kasım'ı bizim fren zaten hafta başından durduruyor. Fren alınmayan seçimleri kâğıt üzerinde izlemeye devam etmeli,
  yoksa bir kez basınca açılmıyor (denendi). Karneye eklenmedi.
- **Zincir geneli rug oranı (22 Aralık):** bütün V4 havuzları 1 Eyl–21 Ara indirildi (`scripts/v4_chain.py`, ~1 saat; veri dalı
  `arastirma/zincir/`: havuz özeti 74 MB + 5+ alıcılı Fomo coin havuzlarının ham olayları 196 MB). Fren: son 24 saatte likidite alan
  havuzların ≥%40'ı ilk 3 saatte (sadece o 3 saatin kayıtlarıyla) boşaltıldıysa alış yok (`scorecard --market-rug ... --market-rug-max 0.4`). Tek başına fayda yok;
  **bizim frenle birlikte** aday 2: 14 haftanın hiçbiri eksi değil, kötümser dahil (A +18.810 / kötümser +15.107, B +1.390 /
  +1.240); 1-8 Ekim ve 5-12 Kasım haftalarında hiç alış yok (0). %35 ve %45 de aynı; 12 saatlik hafta başı kaydırmada A'da
  zararsız başlangıç 4/14 → 10/14. 8 ayardan seçildi. Karneye 5. aday (sınav yeni günleri zincirden indirir, ~20 sn/gün).
- **DÜZELTME (22 Aralık akşam, bağımsız kontrol `/mnt/project-files/dogrulama/iki_fren_dogrulama.md`):** yukarıdaki aday
  rakamları **şişikti**, iki ölçüm hatası yüzünden: (1) sınav satılamayan (honeypot) coinleri satılmış sayıyordu — botun kendi V4
  satış simülasyonuyla (`scripts/sell_check.py`) 730 seçimin 160'ı alışta satılamaz (bot bildirmezdi), Kas-Ara'da "self" 17/17,
  pm_adder'ın çoğu; (2) 3 saat çıkış fiyatı son Fomo fiyatlarının medyanından okunuyordu, son dakikada çöken coinde fazla yüksek
  (ör. −%55 yazılan, gerçek −%98,6). Şimdi: alışta satılamayan alınmıyor, sonradan satılamayan kısım 0 (`scorecard --sellable`),
  çıkış fiyatı havuzun alarmdan bu yana kendi hareketinden. Kontrolün işaretlediği 154 coinin 154'ünü biz de bulduk (+15).
  Düzeltilmiş (aynı kurallar), normal hesap, A toplam | B haftalar (5 Kas…10 Ara) | 17-21 Ara:
  aday 1 +16.080 (2 zarar hf) | −42 −193 +294 −81 +333 −35 | −241; aday 2 ve 3 B'de aday 1 ile aynı (self coinlerin hepsi alışta
  satılamaz), A +10.877 / +9.234; aday 4 ve 5 (frenler) A +9.769 (3 zarar hf) | 0 0 +205 −81 +333 −35 | −241. Kötümser B: aday 1
  +113, aday 4-5 +154. Ana yöntem B: +40 −48 +135 −232 −636. **Hiçbir adayda 14 hafta zararsız değil; Kas-Ara kârı ~$0-400.**
  Karne 24 Aralık'tan itibaren satış kontrolüyle çıkar (`sellable_top15.parquet` veri dalında).
- İşe yaramayanlar: havuz derinliği eşiği (Eylül'ün büyük kazananları sığ havuzlardaydı); erken çıkış 15-120 dk (hepsi daha kötü).
- **Rug kalıpları** (V4 havuzuna ilk likiditeyi ekleyen, hook, ücret; zincirden): (1) "kendi likiditesi": coin kontratı likiditeyi
  kendisi ekliyor, ücret %0,25, hook yok, havuz ~$3-5 bin, bildirim havuz açılışından 1-2 dk sonra, her coinde **yeni cüzdan** →
  Eylül'ün asıl kazancı (seçimlerin %72'si 5x) ama 22 Eki'den beri %70-75'i boşaltıldı; 5 Kas −535'in nedeni (12 seçimin 5'i).
  (2) 29 Eki haftası: PositionManager, hook yok, ücret 1 → 7/7 boşaltıldı. Cüzdan geçmişi işe yaramaz. "Kalıbın son 14 gündeki
  rug oranı ≥ %50 ise alma": 5 Kas'ı artıya çeviriyor ama kazananları da kesiyor — en iyi %5 toplam 46.236 → 41.250 (Aralık'ın iki
  zarar haftası kalıyor), en iyi %15 2.737 → 1.581 (zarar haftası 1 → 2). **Rug elemek "hiç zarar haftası" hedefini sağlamıyor**;
  kazandıran ve rug çeken coinler aynı grup.
- **Karar (kullanıcı, 22 Aralık, "her ikisi"):** (a) karnede aday bölümü "Pons dışı + sadece V4 + en iyi %15" (`scorecard.py
  --only-v4`, `picks_top15.parquet`, `pool_depth_top15.parquet`); **bota alma ölçütü: 24 Aralık'tan 4 ileri hafta, kötümser dahil
  hiç zarar haftası yok**; o zamana kadar bota / canlıya dokunulmaz. (b) Seçim modeli zaman sırasıyla (her hafta sadece önceki
  veriyle) yeniden eğitilip aynı ileri haftalarda yan yana ölçülecek; ihtimal uyumuna bakılacak.
- **Yeniden eğitim (22 Aralık, sonuç):** sınavın modeli zaten her gün önceki bütün günlerle eğitiliyor; denenen: son 28 gün penceresi,
  yarı ömrü 14 gün ağırlık, 5x etiketi (3 saatte 5x) + ağırlık, sadece Pons dışıyla eğitim (her gün yalnız o günden ≥ 6 saat önce
  bilinen etiketlerle). Aynı sınavda (V4 + %15, 5 Kas | 12 Kas – 10 Ara): taban −535 | +247 +444 +228 +126 +156 · ağırlıklı −741 |
  +185 +194 +629 −646 +230 · 5x etiketi −586 | −255 +176 −139 −916 +745 (kötümserde de aynı sıra). İhtimal uyumu (Pons dışı %15,
  12 Kas – 16 Ara): taban tahmin %48 ↔ gerçek 2x %42, ağırlıklı %51 ↔ %44, 28 gün %60 ↔ %41, 5x etiketi %10 ↔ %9. **Ağırlık uyumu
  biraz düzeltiyor ama seçimi iyileştirmiyor → model değiştirilmedi, karneye eklenmedi; aday tabanın modeliyle izleniyor.**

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

## 7. Veri ve araçlar

**Arşiv:** `veri` dalı. Kökte günlük parquet (1 Eylül – 10 Kasım tam), sonrası `robinhood/<gün>/` (bottan her gece). İşlenmiş dosyalar
`arastirma/<gün>/` ve `arastirma/haftalik/` (içerik `arastirma/README.md`). `solana/` ve `bnb/` eski, artık büyümüyor.
Ortamı kurma: yukarıda "Araştırma ortamını kurmak". Elle yeni gün: `fomo_download.py <gün> yeni.db` → `data_merge.py yeni.db fomo.db`
→ `data_export.py fomo.db <veri klasörü>` → veri dalına commit/push.

**Kullanılan betikler (`scripts/`)** — bırakılan araştırmaların betikleri de depoda durur, listesi `docs/ARSIV.md` §7:

| Tür | Betik | Ne yapar |
|---|---|---|
| Veri | `fomo_download.py` | Zincirden bütün Fomo işlemleri (günde ~300k) |
| Veri | `data_merge.py` | Yeni indirilen işlemleri ana veritabanına ekler |
| Veri | `data_export.py` / `data_import.py` | `veri` dalı arşivi |
| Veri | `fomo_supply.py` | Coin arzları (FDV için) |
| Veri | `pons_launches.py` | Bütün Pons lansmanları (token, curve, geliştirici) |
| Veri | `solana_import.py --chain robinhood` | `veri` dalındaki `robinhood/` günlerini işlem veritabanına yükler (adı eski) |
| Araştırma (2. adımın temeli) | `winner_study.py` | Fomo 3./5./10./20. alıcı anları + özellikler + sonraki zirve |
| Araştırma (3. adım) | `profit_study.py` | Modeli işlemin net getirisiyle eğitir; 2x / kâr>0 / getiri modelleri hafta hafta |
| **Standart sınav** | `scorecard.py` | Kullanıcının test ölçütü: haftalık kasa, sabit tutar, alış gecikmesi, dolar hedefi; her yöntem bununla ölçülür (§4.16) |
| **Standart sınav** | `pool_depth.py` | Seçimlerin havuz derinliği + ücreti zincirden (§4.16b); `--reuse` eski ölçümü kullanır, sadece yeni seçimler ölçülür |
| **Standart sınav** | `risk_flags.py` | Botun rug bayrağı (son havuzun hook'u + bugünkü `owner()`) seçimler için → `scorecard.py --risky` (§4.16d) |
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
