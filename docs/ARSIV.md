# Arşiv (tarihçe) — yeni oturumda okunması GEREKMEZ

22 Aralık 2026'da `PROJE.md` kısaltılırken alınan **birebir kopya**. Güncel durum, ölçüt ve işler `PROJE.md`'dedir; çelişki
olursa `PROJE.md` geçerlidir. Buraya sadece eski bir bulgunun ayrıntısı gerekince bak:
`grep -n "^### 4.5e" docs/ARSIV.md` → sadece o bölümü oku. Bölüm numaraları (§) aynıdır.
Sonradan eklenen kopyalar (dosyanın sonuna doğru): `CLAUDE.md`'nin eski durum bölümü, `PROJE.md` §4.16c/§4.16f (23 Aralık öncesi)
ve `PROJE.md` "Nerede duruyoruz" + §4.16c-§4.16j tam metni (31 Aralık; başlıklarında "tam metin, 31 Aralık").

**Uyarı (23 Aralık denetimi, `DENETIM.md`):** bu arşivdeki 22 Aralık öncesi bütün kâr, kasa çarpanı ve geçti/kaldı rakamları
satılamayan (honeypot) coinler satılmış sayılarak ölçüldü ve **şişiktir** (ana yöntemde yayınlanan kârın ~%80'i). Düzeltilmiş
haftalık tablo ve bulgu bulgu durum `DENETIM.md`'de.

<!-- ARSIV: PROJE.md 22 Aralık 2026 (başlangıç) -->
# Fomo Coin Tarayıcı — Proje Belgesi

Son güncelleme: 17 Aralık (haftalık sınav §4.16c; BNB gerçek verilerle sınav §4.17; denetim, yeni test ölçütü, standart sınav; **yeni sohbete devir aşağıda**). Bu belge projenin tek özetidir: ne yapmak istiyoruz, plan, nerede
duruyoruz, ne biliyoruz, neyi bıraktık. Eski ayrıntılar ve silinen betikler git geçmişinde.

## Yeni sohbete devir (10 Kasım) — yeni oturum ÖNCE BUNU okusun

### Projenin amacı (kullanıcı, 10 Kasım — eski hedeflerin yerine)
**"Amacım test yapmak: kârlı bir yöntem bulabilir miyiz. Bot, kurulum ve canlıya geçiş ikincil. Önce testte tatmin edici
sonuç, sonra canlı."** Gerçek parayla deneme önerilmez. Bot şimdilik sadece veri toplayıcı; yeni bot özelliği yapılmaz.

### Test ölçütü (her yöntem bununla ölçülür: `scripts/scorecard.py`)
Haftalık kasa **$1.000**, işlem başı **$100**, alış gecikmesi **10 sn** (ileride otomatik işlem düşünülüyor; kullanıcının
tepki süresi etken değil), masraflar dahil, modelin görmediği haftalar. **Geçme: haftada en az +$500 net.** (Eski "haftada
kasa 2x" hedefi kalktı.) Yanında gösterilenler: en iyi işlem hariç kâr; kötümser koşul (`--depth-scale 0.5 --delay 30`).

### Nerede duruyoruz
- **Denetim yapıldı: `DENETIM.md`** (neyi yanlış yaptık, neyi atladık). Özeti: hiç ölçüt koymadan test ettik, pazar küçülürken
  aynı yerde kaldık, pump.fun'da bir ay dağıldık, bot 15 gün kör kaldı (alarm yok), BNB verisine hiç bakmadık.
- **Şimdiki yöntemin karnesi (§4.16):** Robinhood, 5. alıcıda 2x modeli, en iyi %5, "5x olunca hepsini sat, yoksa 3 saatte".
  10 Eylül – 10 Kasım: **8 tam haftanın 7'si geçti** (1 Ekim sonrası temiz haftalar: 5'in 4'ü). Kâr pazarla küçülüyor:
  haftada 248 seçim / +$5.500 → 21 seçim / +$1.200; 5-10 Kasım'da 5 seçim, hepsi zarar. İşlem başı kazanç düşmüyor, fırsat
  azalıyor. Kazanç Pons dışı coinlerden (işlem başı +$63 ↔ Pons +$7). "5x'te yarısı, kalanı 10 dk" kuralı daha kârlı
  görünüyor (birkaç coine bağlı).
- **Haftalık sınav 17 Aralık (§4.16c, ana yöntem = Pons dışı + yan kural; düzeltilmiş ölçüm):** 10 – 16 Ara haftası **−$684,
  KALDI** (11 seçim; en iyi hariç −770, kötümser −708; eski yöntem −773; düzeltmeden önceki karne −353'tü). Son 4 hafta 0/4
  (+76, +439, −306, −684), 5 Kasım'dan beri 6 haftanın hiçbiri geçmedi; tam haftalar ana 7/14 ↔ eski yöntem 10/14. **Neden:**
  §4.16e (5x'ler pazarla bitti + 3 Aralık'tan beri V2/V3 rug dalgası). Veri sağlığı iyi. Geçmiş haftalar çalıştırmadan
  çalıştırmaya hâlâ biraz değişiyor — açık soru.
- **Sunucu (10 Kasım, kullanıcı kurdu, `435a7a3`):** bot Fomo'nun yeni kontratını görüyor olmalı (B7), yan kural ve 4 Kasım
  modelleri kurulu; Solana toplayıcı kapatıldı, gece gönderimi sadece BNB + Robinhood. `/canli` kapalı.
- **Routine'ler:** haftalık görev `trig_01FWthyECauW2xYUgpiRz1u5` (Perşembe 08:53 İstanbul) **11 Kasım'da yeni sınava çevrildi**:
  `PUSH=1 bash scripts/weekly_exam.sh` → karne → §4.16c tablosuna yeni hafta; model eğitimi ve ana ↔ holder sorusu yok. pump.fun günlük görevi kapatıldı. Tek seferlik kontrol `trig_012NgRgpQkP7GqrxxPx5KFJh`
  (11 Kasım 08:30, eski sohbete düşer).

### Sıradaki işler (bu sırayla; kullanıcı 10 Kasım akşamı 1 ve 2'yi onayladı)
1. ~~**Havuz derinliğini zincirden ölç, karneyi kesinleştir.**~~ **Yapıldı (11 Kasım, §4.16b):** ölçülen derinlik + havuz
   ücretiyle yine 8 haftanın 7'si geçiyor; asıl bulgu haftalık kârın pazarla düşmesi (son üç dönem ~0). Eski not: Karnenin zayıf noktası: `depth_usd` Fomo işlemlerinin fiyat
   etkisinden kaba tahmin ve $100'lık işlemde sonucu en çok o etkiliyor. Yapılacak: seçimlerin bildirim anındaki gerçek
   rezervi (Pons curve: CurveBuy/CurveSell olaylarından ya da curve kontratının rezervi; V4 havuzu: likidite + sqrtPrice,
   `exit_truth.py` olayları ve `live.py` havuz okuma kodları başlangıç) → `scorecard.py`'de tahmin yerine bu kullanılır.
   5x anındaki satış için de o andaki rezerv. Sonuç §4.16'ya.
   **Hazırlık yapıldı (10 Kasım akşamı, RPC'siz oturum):** `scripts/pool_depth.py <fomo.db> picks_top5.parquet
   pool_depth.parquet` alış / 5x / 5x+10 dk / 3 sa çıkış bloklarında derinliği ölçer (V4: Swap'taki likidite + sqrtPrice,
   aralık içi ModifyLiquidity; Pons curve: lansmandan beri bütün CurveBuy/CurveSell'e sabit çarpım uydurma, `fit_spread`
   ~0 değilse curve sabit çarpım değil → önce `--probe` ile olay verisine bak). `scorecard.py ... --depth pool_depth.parquet`
   ölçüleni kullanır (ölçülemeyen an tahmine düşer). Kalan: fomo.db kurulumu + RPC ile çalıştırma (RPC izinli ortamda).
2. **BNB testi (§4.17) — bitti, BNB bırakıldı (kullanıcı 11 Kasım: "kâr etmiyorsa çıkaralım", toplayıcı "tamamen kapat";
   `install.sh` `fombnb`'yi durdurup siler, gece gönderimi sadece Robinhood).** İlk bakış: pazar Robinhood kadar
   büyük (günde ~145 coin 5. alıcıya), 2x/5x oranı ve tahmini derinlik daha düşük. Sınav tahmini derinlikle 2 haftanın 2'si
   kaldı. 11 Kasım: arşiv node'uyla gerçek derinlik / çıkış / ücretle sınav: kendi model 1/2 hafta (+$1.929 / −$538, kâr
   7 isabetten), Robinhood modeli 0/3. İnce veri → öneri: işlem yok, toplamaya devam, 4+ ileri hafta sonra yeniden sınav.
3. ~~**Haftalık görevi yeni ölçüte çevir**~~ **Yapıldı (11 Kasım, §4.16c):** `scripts/weekly_exam.sh` sınavın tamamını tek
   komutla yapar (veri → `winner_study` → `profit_study` → `scorecard --fetch` → `pool_depth --reuse` → karne, ~1 saat);
   görevin istemi buna çevrildi. Holder modeli ve ana ↔ holder sorusu bırakıldı; bot modeli haftalık güncellenmiyor.
   Yolda: `robinhood/` arşivi 26 Ekim – 10 Kasım kördü → 3 Ekim – 10 Kasım zincirden indirilip `veri` köküne parquet olarak eklendi.
4. ~~**Aynı sınavla denenecek adaylar**~~ **Yapıldı (11 Kasım, §4.16d):** hiçbiri 22 Ekim haftasını (5x kuralıyla) kurtarmıyor;
   en iyisi **sadece Pons dışı + yan kural** (7/8, kötümser de 7/8, son 4 haftada tabandan iyi) → **kullanıcı (11 Kasım):
   haftalık karnenin ana yöntemi bu** (eski yöntem karşılaştırma için altta); 15 dk riskli kuralı sınavda
   zararlı (7/8 → 6/8); %10 pay yoğun haftada kasayı bitiriyor (6/8). Haftalık karne Pons dışı adayı da yazıyor.
   **Bot bu yönteme çevrildi (11 Kasım, kullanıcı "evet"):** sadece Pons dışı seçimler bildirilir (`/canli` ve
   `/kagitbildirim`; Pons seçimleri kâğıt testte kalır, `paper_log.pons`, eski satırlar açılışta lansman indeksinden
   doldurulur); takip yan kuralla: "🎯 5x, yarısını sat" → 10 dk sonra "⏱ kalanını sat" → 5x 3 saatte gelmezse "hepsini
   sat" (`live_log.t5`, `sent_rest`); 15 dk riskli kuralı ve rug uyarısı kaldırıldı (`paper.hold5` her zaman 3 sa, risk
   kontrolü artık çağrılmıyor); `/karne` başlığı "Ana yöntem: Pons dışı + yan kural", tüm seçimler / 5x / eski kural altta.
5. ~~**Bot alarmı**~~ **Yapıldı ve sunucuya kuruldu (11 Kasım, kullanıcı; logda hata yok):** `rhscanner/watchdog.py` — 30 dk hiç Fomo işlemi gelmezse
   Telegram'a "⚠️ Bot kör olabilir"; son 6 saatteki işlem sayısı önceki 7 günün aynı uzunluktaki ortalamasının %10'unun altına
   düşerse "⚠️ Fomo işlemleri birden düştü" (26 Ekim'deki gibi eski kontratta az işlem kalınca; 20 Eyl – 10 Kas tam zincir
   verisinde bu oran hiç 0,24'ün altına inmedi, kör bot ~0,003). Durum değişince bir kez yazar, düzelince "✅".
   Haftalık karne de son 14 günün işlem sayısını gösteriyor.
7. **Neden eksiye döndü (17 Aralık, §4.16e):** ~~sınavın iki ölçüm hatası~~ düzeltildi, karneye "V2'siz" aday satırı eklendi (kullanıcı
   "ok"). Açık: V2'siz kuralı ileri haftalarda izle (bota eklemek ayrı karar) · +$500 hedefi bu pazarda gerçekçi mi, konuşulacak.
6. Bekleyen küçük kararlar: depo herkese açık (IP, strateji içinde) → gizli yapılsın mı; B7 kontrolü yapıldı (11 Kasım: bot yeniden görüyor, §0 B7); `PROJE.md` sadeleştirme (1.100 satır).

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
- Venv: `numpy pandas pyarrow scikit-learn` + `requirements-dev.txt`. Testler: 104.

### Çalışma kuralları (özet; ayrıntı `CLAUDE.md`)
Türkçe, kısa, telefondan okunur; sunucu komutları ayrı kod bloklarında; iki dala push (asıl dal + oturum dalı), önce testler;
ölçüm kuralları §6 ("sonuç fazla iyiyse önce hata ara"); kararlar sade dille, seçenekli sorulur; her yeni yöntem önce
`scorecard.py` ile ölçülür, geçti/kaldı diye raporlanır.

Ertelenenler: A7 Base · K3 `VERI_GITHUB_TOKEN` yenileme (Aralık sonu) · seçim payı %10 (yukarıda 4).

## 0. Açık işler (kullanıcı kuralı, 3 Ekim: hiçbir iş atlanmaz)

Kural: konuşulan bir iş bitmeden yeni işe geçilmez. Kullanıcı "şimdilik geç" derse iş burada **ertelendi** olarak
kalır ve her adım sonunda / uygun anda kullanıcıya hatırlatılır. Yeni oturumda önce bu listeye bakılır; iş bitince
satırı silinir (sonucu ilgili bölüme yazılır).

**10 Kasım'dan beri güncel iş sırası devir bölümündeki "Sıradaki işler" listesidir**; aşağıdaki tablo önceki dönemin kaydı
(B2 ana ↔ holder, B4, B6 kararları yeni ölçütle `scorecard.py` üzerinden yeniden ele alınacak).

| # | İş | Durum |
|---|---|---|
| A2 | Taze gün testi: yapıldı (§4.6, 2x %80, 11 seçim); 7 Ekim'de 1-6 Ekim ile tekrarlandı (26 seçim, 2x %71, §4.4c); arşiv 6 Ekim sonuna kadar araştırma DB'sinde. Her gün yeni günler eklenip tekrarlanacak (kâğıt testle birlikte) | sürekli |
| A4 | Kâğıt test değerlendirmesi yapıldı (9 Ekim, §4.7): karne 3-8 Ekim ana model 19 seçim 1,02x (şimdiki kural, iyimser) / 5x kuralı 1,06x; holder modeli 1,14x / 1,13x; aynı günlerin final sınavı (gerçek çıkış) 5x 1,20-1,27x, şimdiki kural 0,86-0,91x. **Kararlar (kullanıcı, 9 Ekim):** 1 satış kuralı 5x → B1 · 2 `/canli` **açılmıyor** ("henüz istediğimiz seviyede değiliz") · 3 model: kârlı olan hangisiyse → B2 · 4 seçim payı %5 ölçülsün → B3 · 5 hedef tutmadı → iyileştirme çalışmaları (B4) · 6 yeniden eğitim → D8 · 7 pump.fun: kâr hedefli model (A8) | kararlar alındı |
| B1 | Satış kuralı 5x (kullanıcı "evet", 9 Ekim): **yapıldı** — `/canli` takibi "2x oldu" yerine 5x'te "🎯 5x oldu, şimdi hepsini sat" (`bot.watch_target`), 3 saatte "⏱ 3 saat doldu, kalanı sat" (`live_step`), takip penceresi 6 saat (`live.LIVE_WINDOW`); bildirimde "5x satış hedefi"; `/karne`'de 5x kuralı ana kural, eski kural karşılaştırma için | yapıldı, sunucuda (9 Ekim) |
| B2 | Model seçimi ("kârlı olan hangi modelse o", 9 Ekim): final sınavı 1-8 Ekim, gerçek çıkış değeri, 5x kuralı (1-7 Ekim haftası): **ana model 1,57x** (33 seçim, 2x %67) ↔ holder modeli 1,25x (31 seçim, 2x %62; 23 seçim ortak); şimdiki kuralla ikisi de ~0,85x. Kâğıt testteki holder önü (1,13x ↔ 1,06x) küçük örnek + iyimser değerleme → **ana model** (gerçek bildirim de onunla); holder kâğıt testte sürüyor, her yeniden eğitimde tekrar bakılır. **15 Ekim (8-15 Ekim sınavı, §4.12):** botun kuralıyla ana 1,92x ↔ holder 2,04x (fark ~1 işlem, gürültü); iki hafta birlikte ana önde → öneri: ana modelde kal. **22 Ekim (15-22 Ekim, §4.13):** botun kuralıyla ana 1,37-1,53x ↔ holder 1,32-1,45x; üç hafta ana ≈ 4,1 ↔ holder ≈ 3,4 → öneri yine ana. **29 Ekim (22-28 Ekim, §4.14):** ana 0,90-0,92x ↔ holder 0,88-0,89x (11 / 18 seçim, ince pazar); dört hafta ana ≈ 3,7 ↔ holder ≈ 3,0 → öneri yine ana. **5 Kasım (29 Eki – 4 Kas, §4.15):** ana 1,31x ↔ holder 1,47x (50 / 44 seçim); beş hafta ana ≈ 4,9 ↔ holder ≈ 4,4, son üç hafta holder önde (1,72 ↔ 1,63) → öneri: ana kalsın; holder gelecek hafta da önde biterse holder | yapıldı: ana model; 15, 22, 29 Ekim ve 5 Kasım önerisi (ana kalsın) kullanıcıya soruldu |
| B3 | Seçim payı ölçüldü (9 Ekim, §4.7): 5x kuralı, gerçek çıkış, kasanın %4/%2/%1'i. **Araştırma 10-30 Eyl** (walk-forward): %2 3,15x/hafta · %3 3,30x · %5 3,12x (en kötü hafta 1,75 → 1,78 → **2,34**). **Taze 1-8 Eki** (geçen haftanın modeli): %2 1,29x · %3 1,47x · **%5 1,72x** (86 seçim, günde ~11; en iyi işlem hariç 1,54x). %5'te likiditesi çekilen pay daha az (taze %16-19 ↔ en iyi %2'de %33). Şimdiki kural her payda zararda. → Küçülen pazarda %5 daha iyi, araştırmada eşit ama daha kararlı. **Kullanıcı "ok" (9 Ekim): seçim payı %5** (`paper.TOP = 0.05`; kâğıt test ve gerçek bildirim; tutar sıraya göre üçte birlerle %4/%2/%1; bildirimdeki 2x ihtimali en iyi %5'in walk-forward oranı: ana 0,51, holder 0,628) | yapıldı, sunucuda (9 Ekim) |
| B4 | Hedef (haftada kasa 2x) tutmadı (gerçek değerle ~1,2-1,7x) → **iyileştirme çalışmaları** (kullanıcı, 9 Ekim); `/canli` hedefe yaklaşınca yeniden konuşulacak. **1. Rug ayırma (9 Ekim, §4.8): elemek zararlı** — riskli seçimler (hook yok / launchpad dışı sahip) 5x kuralının asıl kazananları (işlem başı ~2,6x ↔ normal ~1,3x); elenince araştırmada kasa 3,1x → 1,6-1,8x. Hepsi sonunda çekiliyor ama 5x → çekilme ortanca ~14 dk (26'nın 3'ü 1 dk içinde) → hızlı satış şart. **Ekim'le doğrulandı** (1-8 Ekim, 86 seçim: elemek 1,72x → 1,04-1,27x; riskli seçimlerde 5x ya da 15 dk 1,78x ↔ 3 sa 1,45x). Öneri: riskli seçimleri tut, 5x gelmezse 15 dk'da çık + bildirimde "⚠️ rug riski" uyarısı — kullanıcıya soruldu, cevap yeni sohbette alınacak (9 Ekim akşamı kullanıcı: "bunlar ikincil" — öncelik pump.fun kârlılığı) **Kullanıcı (11 Ekim): "evet"** → bota eklendi: seçim anında `live.risk_check` (havuzun hook'u + `owner()`, satılabilirlik kontrolüyle paralel, 15 sn sınırlı; okunamazsa normal kural), riskli seçimde 5x süre sınırı **15 dk** (`paper.hold5`, kâğıt test ve `/canli`), bildirimde "⚠️ Rug riski yüksek: 5x'te hemen sat, 15 dk'da gelmezse çık", `/karne`'de riskli sayısı ve ⚠️ | **yapıldı, sunucuda (11 Ekim)** |
| B6 | Kârlı motorun (Robinhood, 5x kuralı) geliştirilmesi (kullanıcı, 12 Ekim; B5 yerine). **1. yön: 5x'ten sonra satış** (§4.10): Eylül'de 10 dk tutmak belirgin iyi, Ekim'de küçük ve birkaç coine bağlı; iz kuralı kötü → **kullanıcı (12 Ekim) "ekle": kâğıt teste yan kural** "5x'te yarısı, kalanı 10 dk sonra" (`paper.paper_trade_10`, `LATER10`; kalan yarı 10 dk'da son Fomo fiyatıyla, o anda havuzun likiditesi çekilmişse 0; 5x gelmezse 5x kuralının işlemi; `/karne`'de ayrı kasa). Gerçek bildirim (`/canli`) değişmedi. 1-2 hafta sonra 5x kuralıyla karşılaştırılacak (~26 Ekim). **Final sınavı 15-22 Ekim (§4.13):** yan kural kasada ana 1,86-2,07x ↔ botun kuralı 1,37-1,53x, holder 2,08-2,26 ↔ 1,32-1,45 (5x yapan 7-8 coin; en iyi işlem hariç de önde) → `/karne` ile birlikte ~26 Ekim'de karar. **2. yön hız: yapıldı** (§4.11, kayıp yok). **3. yön seçim payı %10: yarım** (§4.11; ön bakış belirsiz, zincir indirmesi ~290/956). **29 Ekim (§4.14):** 22-28 Ekim'de 5x'e sadece 1-2 seçim ulaştı → yan kural botun kuralıyla aynı; bu hafta "2x'te hepsini sat" 1,06-1,07x ↔ 5x 0,92x (tek hafta, ince pazar; bilgi için). `/karne` 26 Ekim'den beri kör (B7) → ~26 Ekim kararı için karne düzeltme kurulduktan sonra en az bir hafta okunmalı. **5 Kasım (§4.15):** yan kural iki modelde de önde (ana 1,54 ↔ botun kuralı 1,31; holder 1,73 ↔ 1,47; en iyi işlem hariç de) — üç sınavın ikisinde belirgin önde, birinde eşit → `/canli` takibini yan kurala çevirmek kullanıcıya önerildi; "2x'te hepsini sat" bu hafta kötü (0,87-1,02) | yan kural sunucuda (10 Kasım); `/canli` için **acele yok** (kullanıcı, 10 Kasım: yan kurala geçiş karne birikince yeniden konuşulur); 3. yön duraklatıldı |
| B7 | **Fomo'nun yeni kontrat çifti (29 Ekim'de bulundu):** 26 Ekim ~14:00 UTC'den beri Fomo işlemleri entry `0x5567954c…` / executor `0x0729e2a4…` üzerinden (ilk işlem 22 Ekim 17:44; BNB'de aynı adresler). Bot eski çifti okuduğu için kördü (Robinhood gece arşivi 27-28 Ekim 32 / 58 işlem; BNB `fomo_*` dosyaları ~5-10 KB). Düzeltme: `fomo.py` `FOMO_ENTRIES` / `FOMO_EXECUTORS` / `FOMO_CONTRACTS` (iki çift), `bnb.py`, `fomo_download.py`, holder/sistem adres kümeleri; yeni çiftte satışın USDG ayağı olayda da var. Yeni cüzdanlar: alımda token ödeyenden farklı bir adrese gidiyor (kullanıcılar yeni akıllı cüzdanlarda) → ilk alıcıların geçmişi (`paper_book`) bir süre zayıf; USD'siz alım payı %6 → %13-22 | **Sunucuya kuruldu (10 Kasım, kullanıcı; sunucu `e037f1f`, üç servis açık)**; **Doğrulandı (11 Kasım):** `veri` dalında `robinhood/2026-11-10` 5.861 işlem (kurulum 13:50 UTC → ~10 saat; önceki günler 10-35), `bnb/2026-11-10` 9.802 kayıt, Solana gönderilmedi (beklenen) | **yapıldı** |
| B8 | **Solana gece gönderimi 27 Ekim'den beri takılı** (10 Kasım bulundu): `fomosol-export` günü gönderiyor, sonra `exports` tablosuna işaret yazarken `database is locked` ile çöküyor (toplayıcı aynı DB'ye sürekli yazıyor) → her gece aynı günde kalıyor, `veri` dalında Solana 27 Ekim'de bitiyor (toplayıcı çalışıyor: dakikada ~300-450 işlem). Düzeltme: `solana.db` WAL kipinde (toplayıcı açılışta, gönderim de dener), işaret yazımı kilitlenirse 30 sn arayla 20 kez yeniden dener (`solana_export.mark_exported`) | sunucuda (10 Kasım); aynı gün Solana tamamen durduruldu (A9), gönderim artık yapılmıyor |
| A8 | Pump.fun araştırması (Robinhood'daki adımlar: güvenlik, yükseliş kriterleri, simülasyon, kâğıt test). 4 Ekim: ön çalışma (§4.5c). 8 Ekim: 4,7 günle ilk walk-forward model (§4.5d): en iyi %2'de 1 sa 2x %40 (Robinhood %54-60), günde ~25 seçim, mezuniyet çöküşü riski. Mezuniyet ayrımı: curve %90+ coinler hariç → en iyi %2'de 2x %47, tuzak %0 (§4.5d). 8 Ekim simülasyon: kârsız (5x kuralı 0,81x, 2x'te hepsi 0,85x; seçimler 2x yapıp 3 saatte 0,2'ye çöküyor, §4.5d). Kullanıcı kararı (8 Ekim, "ok"): 9-10 Ekim'de A4 ile birlikte yeni günlerle tekrar (`solana_import` → `pump_study` → `pump_rise --max-curve 90` → `pump_sim`); 9 Ekim: yeni günlerle de kârsız (0,69x); düşük hedef/kısa süre ve 3. alıcı da kârsız (§4.5d). Kullanıcı kararı (9 Ekim, "7 a"): son deneme kâr hedefli model → **o da kârsız** (5x kuralı 0,71x, §4.5d). **Kullanıcı kararı (9 Ekim): "pump.fun'u bekletelim, Robinhood'a odaklanalım"** — sunucu veri toplamaya devam eder; ileride daha çok veri ya da yeni fikirle dönülür **Yeniden açıldı (kullanıcı, 9 Ekim akşamı: "kârlılık istediğim seviyede değil çünkü pump.fun'u yapamadık; strateji belirleyip backtest yapmanın bir yolu olmalı; çok dar bir havuzda çalışıyoruz")** → strateji laboratuvarı + tüm-pazar verisi (§4.5e) **Sonuç (9 Ekim gece): insan hızında pump.fun'da sürekli kâr yok** (§4.5e: mezuniyet çevresi tüm-pazar mumlarıyla, büyük coinler) → kullanıcıya a/b/c seçenekleri sunuldu **Tam veriyle (9 Ekim gece): aday strateji** — mezuniyet sonrası hacim patlaması, 5 dk tut (1 dk gecikmeyle 1,13x/işlem, 2 dk'da yok; §4.5e) → önerilen: yeni günlerde ileri test **Kullanıcı (10 Ekim): "a" → günlük ileri test** (`pump_forward.py`, Routine `trig_01EfipfycmUZZEWP3m7oQT9M` her gün 06:52 İstanbul; kural donmuş, ilk ileri gün 9 Ekim; sonuçlar `research/pump_forward.csv`) **19 Ekim'e kadar 11 ileri gün, 105 işlem, işlem başı 1,002x** (en iyi işlem hariç <1) → ~17 Ekim'deki "kâr yoksa kapat" kararı kullanıcıya soruldu (22 Ekim) **Kullanıcı (10 Kasım): kapat** → günlük Routine `trig_01FWwy5Q52vcrrTCfKxohadr` kapatıldı; pump.fun stratejisi bırakıldı (veri toplama ayrı karar, A9) | **kapatıldı (10 Kasım)** |
| A7 | BNB toplayıcı sunucuda çalışıyor (3 Ekim, `fombnb`: dakikada ~110-250 Fomo işlemi, 10-45 flap.sh lansmanı); Base bekletiliyor (kullanıcı onayı; geçmişi istendiğinde indirilir) | Base: ertelendi |
| A9 | `veri` dalı büyüyor (~120 MB/gün: pump.fun + BNB) → ~1 ay sonra GitHub'ın önerdiği sınıra (~5 GB) yaklaşır; daha sıkı biçim (adres sözlüğü, imza sütununu atma) ya da başka depolama gerekecek | **ertelendi** (kullanıcı, 4 Ekim: "acelesi yok, ileride"); ~1 Kasım'dan önce hatırlatılacak; **5 Kasım'da hatırlatıldı (tarih geçti)**. **Ölçüldü (10 Kasım, kullanıcı "evet"):** depo ~3,7 GB (GitHub API); Solana günü ~51 MB, BNB ve Robinhood birkaç MB. Solana 28 Ekim – 10 Kasım birikmişi (~0,7 GB) gönderilince ~4,4 GB, sonra günde ~55 MB → ~10 günde 5 GB. pump.fun bırakıldığı için öneri: Solana'yı GitHub'a göndermeyi durdurmak. **Kullanıcı (10 Kasım): "a" — Solana tamamen durduruldu**: `install.sh` `fomosol` servisini durdurup siler, gece gönderimi artık sadece BNB + Robinhood (`solana.db` sunucuda kalır; `veri` dalında `solana/` 27 Ekim'e kadar). Depo ~3,7 GB'ta kalır, büyüme günde birkaç MB | **yapıldı (10 Kasım), sunucuya kurulacak** |
| D8 | Robinhood gece arşivi kuruldu; haftalık yeniden eğitim `scripts/retrain.py` (oturumda). **İlk eğitim 9 Ekim yapıldı**: 3 Eylül – 7 Ekim (22.052 an, 2x 7.178), iki model (`paper_model.json` 20 kriter, başlangıç eşiği 0,5317; `paper_model_h.json` 28 kriter), canlı kriter eşitliği tamam; sunucuda (9 Ekim akşamı, karne doğrulandı). Kâğıt testte eski model seçimleri ile yenileri karneyi karıştırır (karne alt satırı eğitim tarihini gösterir). **Haftalık Routine kuruldu** (kullanıcı "evet", 9 Ekim): her Perşembe 08:53 (İstanbul), `trig_01JPfYL4syxBEs2mUJrHQfkL` (9 Ekim akşamı yeni sohbete taşındı; eskisi `trig_01Vd1J2yVyuye8obmrZqtzzV` kapalı); önce eski modellerin haftalık final sınavı (ana ↔ holder), sonra yeniden eğitim. **15 Ekim: ilk Routine yapıldı** (§4.12): ana model 3 Eyl – 14 Eki 22.937 an (2x 7.474), eşik 0,4980; holder 17.931 an (18-29 Eyl transfer logu disk sınırı yüzünden indirilemedi → eğitim dışı), eşik 0,5198. **22 Ekim: ikinci Routine** (§4.13): iki model 3 Eyl – 20 Eki 23.936 an (2x 7.777), eşik ana 0,4889, holder 0,4783 (transfer logu bu kez tam); sunucuya kurulacak. **29 Ekim: üçüncü Routine** (§4.14): iki model 3 Eyl – 28 Eki 05:19, 24.418 an (2x 7.909; geçen haftadan sadece +482 an — pazar küçüldü), eşik ana 0,4228, holder 0,4343; Fomo'nun yeni kontratlarıyla eksik günler zincirden tamamlandı; sunucuya kurulacak. **5 Kasım: dördüncü Routine** (§4.15): iki model 3 Eyl – 4 Kas 05:54, 24.801 an (2x 8.006), eşik ana 0,4744, holder 0,4835; 29 Eki – 5 Kas zincirden (bot kördü); sunucuya kurulacak. **11 Kasım: haftalık görev yeni sınava çevrildi** (devir iş 3, §4.16c): artık yeniden eğitim yok, sadece `weekly_exam.sh` karnesi | haftalık yeniden eğitim bitti; haftalık sınav sürüyor, sonraki 12 Kasım |
| K3 | `VERI_GITHUB_TOKEN` ~1 Ocak'ta dolar → yenileme hatırlatması (Aralık sonu) | Aralık · **bitti: 29 Aralık'ta yenilendi (kullanıcı)** |

## 1. Amaç (kullanıcı kararları, 2 Ekim)

Bot, Fomo uygulamasında (Robinhood Chain) **yeni çıkan coinler** arasından **yükselme ihtimali en yüksek olanları**
bulur, güvenlik taramasından geçemeyenleri sessizce eler, kalanları kullanıcıya rapor olarak gönderir.
**Alıp almama kararı kullanıcınındır.** İşlemler elle, Fomo'da yapılır; bot alım-satım yapmaz.

| Konu | Karar |
|---|---|
| Rapor | **Güven puanı** + **2x ihtimali** (model puanı ve detayı: puanı en çok etkileyen nedenler) + bildirim fiyatı |
| Başarı | Coin **bildirim anındaki fiyatın brüt 2x'ine** ulaşır. Süre önemsiz, üst sınır yok. Kayma ve komisyon başarı tanımına girmez. (Seçim ölçüsü; kâr satış kuralına bağlı: 9 Ekim'den beri 5x kuralı, aşağıda.) |
| Bildirimden sonra | **9 Ekim'den beri (kullanıcı "evet"): bot coin bildirim fiyatının 5x'ine ulaşınca "🎯 5x oldu, sat", 3 saatte ulaşmazsa "süre doldu, sat"** der (önce: "2x oldu"); likidite çekilirse **"⚠️ likidite çekiliyor"**. Satış kararı kullanıcının. |
| Bildirim sayısı | Mümkün olduğunca az. Eşik, backtest'in "günde kaç bildirim · yüzde kaçı 2x" tablosuna bakılarak birlikte seçilir. |
| Güvenlik — eleme | **Sadece satılamama elenir:** honeypot ya da toplam alım+satım vergisi **≥ %10**. Satılabilirlik doğrulanamazsa coin elenmez, raporda "⚠️ satılabilirlik doğrulanamadı" yazar. |
| Güvenlik — rapor | Diğer 14 kontrol **eleme yapmaz**, raporda tek tek görünür (bilinmeyen "bilinmiyor" yazar). Ayrıca 0-100 **güven puanı**; her kontrolün puana etkisi geçmiş veride tuzak oranını ne kadar artırdığına göre belirlenir. |
| Güvenlik — kaynak | Kendi zincir kontrollerimiz + GoPlus + GeckoTerminal + DexScreener (hepsi ücretsiz, Robinhood Chain'i destekliyor). Dış kaynaklar yeni coinlere geç yetişiyor (40 dk'lık coinlerin çoğunda honeypot "bilinmiyor") → asıl yük zincir kontrollerinde, dış kaynak ikinci görüş. |
| "Tuzak" tanımı | Güvenlik ölçümünde kötü coin = **satılamayan** (honeypot/yüksek vergi) ya da **rug** (likidite çekildi / fiyat kısa sürede %90+ çöktü, 2x görmeden). Normal sönen coin güvenlik değil, yükseliş konusu. |
| Kriterler | Model puanı kullanılabilir; kullanıcı puanın detayını görür. |
| Veri | Her kriter **gerçek Fomo zincir verisiyle** backtest edilir; DexScreener vb. tahmini veri karar ölçüsü olmaz. |

**3. adım (simülasyon) kararları (2 Ekim):** tutar güvene / 2x ihtimaline göre değişir · 2x'te **yarısı satılır**, kalanı
devam eder · **%50 düşüşte satılır** (zarar-kes) · hedef **haftada kasayı 2x** (kasa belli değil → sonuç kasaya oranla) ·
tablo **brüt ve masraflı** (Fomo komisyonu yön başına en az $0,95 + kayma) yan yana. Varsayılan tutar: 2x ihtimali
yüksek → kasanın %4'ü, orta → %2, düşük → %1 (kullanıcı değiştirebilir). Kalan yarı için üç kural yan yana: zirveden
%50 düşünce sat / 24 saat sonra sat / hiç satma. **Bildirimden sonra "⚠️ likidite çekiliyor" uyarısı da olacak**
(kullanıcı istedi; 4. adım).

**2. adım kararları (2 Ekim; 3 Ekim'de değişti → bildirim anı 5. alıcı, 20 kriter, en iyi %2, §4.4 C+D):** bildirim anı = Fomo'da **3. alıcı** · modelde **17 kriter** (§4.2'deki güçlü/orta olanlar;
etkisiz 9'u çıktı) · tutar kasanın %4 / %2 / %1'i (2x ihtimaline göre) · kullanıcının **tepki süresi ~30 sn** (simülasyonun
asıl ölçüsü; 60 sn üstü zararlı çıktı → bildirim hızlı olmalı, Fomo'da coini açan link) · otomatik alım **yok**.

**Kapsam (2 Ekim; 3 Ekim'de değişti → kullanıcı: "önceliğimiz pump.fun, en az Robinhood kadar iyi"; BNB verisi de toplanıyor, Base ertelendi, §2 adım 6):** şimdilik **sadece Robinhood Chain**. Fomo'da Solana (pump.fun), BNB, Base vb. zincirlerden de coin
var; bunları görmüyoruz, yani kısıtlı bir havuza bakıyoruz. Robinhood Chain'de sistem kanıtlanınca aynı yöntem diğer
zincirlere taşınacak. **Kullanıcı istedi: her adım sonunda bunu hatırlat.**

Değişmeyen eski kararlar: sadece ücretsiz kaynaklar (X/Twitter API yok), Fomo "thesis" yazıları kullanılmaz.

**Neden yeniden hizalandı:** 24–27 Eylül'deki bot bu hedefe yakındı (güven + momentum puanı, bildirim). Sonra
DexScreener ölçümleri sahte sonuç üretti, bot sadeleştirildi ve araştırma "botun kendisi alıp 1 saat tutsa kaç $
kazanır" sorusuna kaydı (çıkış stratejileri, kayma, $ kâr). Kullanıcı satışa botun karışmasını istemiyor; o işler
bırakıldı.

## 2. Plan (her adımın sonunda durup kullanıcıyla bakılır; onaysız sonraki adıma geçilmez)

| Adım | Ne | Durum |
|---|---|---|
| **0** | Temizlik + bu belge + veri arşivini güncelleme | bitti (2 Ekim) |
| **1** | **Güvenlik kriterleri (birlikte).** Her kontrol için: ne kontrol ediyor, neyi eliyor, geçmiş veride kaç coini eledi, elenenler gerçekten kötü müydü. Ekle/çıkar; hangisi **eler**, hangisi raporda **yazar**. | bitti (2 Ekim): §1 kararlar, §4.1 ölçüm |
| **2** | **Yükseliş kriterleri (backtest ile, birlikte).** Aday kriterler tek tek: 2x oranını ne kadar artırıyor, görmediği günlerde tutuyor mu. Bildirim anı karşılaştırması (Fomo'da 3./5./10. alıcı). Kriter listesi + model. | bitti (3 Ekim): 5. alıcı, 20 kriter (§4.4 C+D), en iyi %2; holder'lı ikinci model kâğıt testte (§4.6) |
| **3** | **Simülasyon (karar kapısı).** Güvenlik elemesi + model uçtan uca geçmiş veride: günde kaç bildirim, kaçı 2x, girseydik sonuç ne olurdu. "Yeterince kâr" tanımı ve 2x olmayanların nasıl sayılacağı bu adımda birlikte belirlenir. Yetmezse 1/2'ye dönülür. | yapıldı, **kapı açık kaldı**: hedef (haftada 2x) son haftada tutmadı (masraflı 1,66x); kullanıcı kâğıt teste geçmeyi seçti → karar A4'te (§0 D7) |
| **4** | **Bot.** Bildirim (güven + 2x ihtimali + nedenler), "2x oldu" haberi, karne. Kriterler kesinleşmeden bota dokunulmaz. | **sürüyor**: kâğıt test kuruldu (3 Ekim, §3) |
| **5** | **Canlı izleme.** Karne (bildirimlerin kaçı 2x yaptı) simülasyonla karşılaştırılır. | kâğıt test sürüyor (A4: ~8-10 Ekim) |
| **6** | **Diğer zincirler** (Solana/pump.fun, BNB, Base…): Fomo'daki diğer zincirlere aynı yöntem; her zincir için ayrı veri ve güvenlik kontrolleri. | **sürüyor, öncelik pump.fun** (3 Ekim, kullanıcı: "pump.fun'da en az Robinhood kadar iyi"): pump.fun ve BNB verisi toplanıyor (§4.5, §4.5b); araştırma ~9-10 Ekim (A8); Base ertelendi |

## 3. Şu anki durum

**Güncel (11 Kasım):** bot "Pons dışı + yan kural" yöntemine çevrildi (§4.16d, devir iş 4): sadece Pons dışı seçimler
bildirilir, 5x'te yarısı / 10 dk sonra kalanı, 15 dk riskli kuralı kaldırıldı (aşağıdaki 11 Ekim B4 maddesi geçersiz).

**Güncel (12 Ekim):** kâğıt teste yan kural "5x'te yarısı, kalanı 10 dk sonra" eklendi (§0 B6, §4.10); `/karne`'de
5x kuralının altında ayrı kasa.
**Güncel (11 Ekim):** B4 bota eklendi — riskli seçimde (havuzda hook yok ya da sahibi launchpad dışı) 5x kuralının
süre sınırı 15 dk, bildirimde rug uyarısı (§0 B4).
**Güncel (9 Ekim) — aşağıdaki eski maddelerden önce gelir:** kâğıt testte seçim payı **%5** (`paper.TOP`), modeller 7 Ekim'e
kadar eğitildi (`paper_model.json` ana, `paper_model_h.json` holder; gerçek bildirim ana modelle), satış kuralı **5x**
(`/karne` önce 5x kuralını, sonra eski kuralı karşılaştırma için gösterir; `/canli` açılırsa takip "🎯 5x oldu, sat" /
"⏱ 3 saat doldu, kalanı sat", 6 saat pencere, likidite uyarısı net-likidite kuralıyla). `/canli` kapalı. Üç servis
(`rhscanner`, `fomosol`, `fombnb`) ve gece veri gönderimi çalışıyor. Aşağıdaki "en iyi %2", "2x oldu" geçen eski
maddeler tarihçedir.

**Sunucudaki bot (`rhscanner/`, systemd servisi):**
- (Eski akış, bildirimleri kapalı) Fomo işlemlerini izliyor. Bir coin 10 dakikada yeterli alıcıya (`/minalici`) ve
  hacme (`/minhacim`) ulaşınca güven taraması yapıyor, skor `/minskor` üstündeyse rapor gönderiyor — bildirimler
  kapalıyken de analiz yapıyor (§0 D6).
- Güven taraması: satılabilirlik, honeypot simülasyonu, kontrat, likidite, V4 hook, holder, geliştirici geçmişi,
  sniper/bundle, sahte hacim (Fomo churn). Ayrıntı: `README.md`. 1. adımda tek tek gözden geçirilecek.
- **Kâğıt test (3 Ekim, `paper.py`, `/karne`, kullanıcı kararı "b"):** Fomo'da 5. alıcıya ulaşan her yeni coin 20
  kriterle (§4.4 C+D) puanlanır; son 2 günün puanlarının en iyi %2'si seçilir; her seçim için sanal işlem (30 sn sonra
  alış, 2x'te yarısı, iz kuralı, %50 zarar-kes, komisyon + kayma, $1.000 kasanın %4/%2/%1'i). Para harcanmaz, mesaj
  yok (`/kagitbildirim ac` ile açılır). Model `scripts/paper_export.py` ile eğitilir (JSON = sklearn birebir; canlı
  kriter kodu araştırma tablosuyla 300 coinde birebir); ilk alıcı geçmişi `paper_book.json`'dan başlar, canlıda büyür.
  Satış $'ı artık canlıda da USDG transferinden okunuyor (`fomo.fetch_sell_usd`). Yeniden başlatmada açık sanal
  işlemler kaybolur (sonuçsuz kapanır). Eski kayıt modu (`scan.py`, `/kayit`) silindi.
- **İkinci model (+ holder, 3 Ekim, §4.6, kullanıcı "ekle"):** aynı coinler 20 kriter + 8 holder kriteriyle de
  puanlanır (`paper_model_h.json`, tablo `paper_log_h`), kendi son 2 günlük en iyi %2'si ve kendi sanal işlemleri;
  `/karne` ikisini alt alta gösterir. Holder bilgisi coinin Transfer loglarından (ilk Fomo işleminden 1 saat öncesi /
  lansmandan 5. alıcının bloğuna; coin başına ~0,2-7 sn); 5. alıcı ilk Fomo işleminden 1 saatten geç geldiyse boş
  (araştırmadaki gibi). Canlı hesap araştırma tablosuyla 300 coinde birebir. Gerçek bildirim (`/canli`) ana modelle.
- **5x kuralı (6 Ekim, §4.4c, kullanıcı "evet"):** aynı seçimlere (iki modelde de) ikinci bir sanal işlem: iki ardışık
  alım bildirim fiyatının 5 katına ulaşınca hepsi satılır; gelmezse 3 saat sonra son Fomo fiyatıyla satılır, ama o
  anda coinin en son V4 havuzunun net likiditesi zirvesinin %20'sinin altındaysa değer 0 (`bot.pool_pulled`; havuz yoksa
  — coin hâlâ lansman curve'ünde — Fomo fiyatı). Zarar-kes yok. `/karne`'de ayrı satır (5x yapan, 3 saatte satılan,
  likiditesi çekilmiş, sanal kasa), son seçimlerde her birinin 5x durumu. `/kagitbildirim ac` ise 5x anında "🎯 5 katına
  ulaştı, şimdi hepsi satılır" mesajı gelir (kuralın hız gerektirdiğini pratikte görmek için). Güncellemeden sonra son
  ~3 günün seçimleri de geriye dönük hesaplanır (eski 5x'ler için mesaj gitmez).
- **Denetim düzeltmeleri (3 Ekim, §0 D1-D6, D10; kullanıcı onayıyla):** güven raporu §1 kararına göre yeniden yazıldı
  (`safety.py`: tek güven puanı = model; 14 kontrol sabit sırayla ✅/⚠️/❔; GoPlus + GeckoTerminal + DexScreener ikinci
  görüş, `/check` de aynı rapor) · bildirimde ham birim fiyatı yerine piyasa değeri ve 2x hedefi · "2x oldu" 30 gün
  izlenir, yeniden başlatmada kaybolmaz · takipteki coinler ve sanal işlemler veritabanında, yeniden başlatmada geri
  gelir (kaldığı bloktan devam ederse ısınma atlanır) · eski akış bildirimleri kapalıyken analiz yapmaz · RPC 10M blok
  sınırı: uzun log aralıkları bölünüyor (lansman/geliştirici/hook kontrolleri bu yüzden hep "bilinmiyor" çıkıyordu) ·
  bildirim sayısı en iyi %2 (günde ~6-10) kullanıcı onayladı.
- **Sunucu belleği (3 Ekim, D9):** 952 MB'ın ~360'ı kullanımda; 2 GB swap dosyası eklendi (`/swapfile`, `/etc/fstab`). Ubuntu güncellemeleri için yeniden başlatıldı (K2), üç servis kendiliğinden açıldı.
- **Gerçek bildirim hazır, kapalı (3 Ekim, `live.py`, `/canli ac|kapat`):** kâğıt testin seçimi → satılamama elemesi
  (Pons coini geçer; diğerleri V4 satış simülasyonu: geri dönerse ya da vergi ≥ %10 ise elenir; havuz/alıcı
  bulunamazsa "⚠️ doğrulanamadı" ile gider; coin başına 5-12 sn) → hızlı mesaj (2x ihtimali ~%61, puanı en çok
  yükselten 3 kriter, GeckoTerminal linki) → yanıt olarak güven raporu + model güven puanı (`trust_model.json`,
  §4.1 tuzak modeli, AUC 0,84) → sonra "2x oldu" ve V4 havuzundan likidite çekilirse uyarı (ilk 6 saat).

## 4. Şimdiye kadar bilinenler

(Bu girişteki maddeler eski araştırma, 17–28 Eylül; fiyat = son 3 alımın ortancası, sonradan hatalı bulundu §6.2.) Bunlar yön gösterir; 2x tanımı (bildirim fiyatından, süresiz) ile 2. adımda **yeniden ölçülecek**.
- Günde ~2.000 yeni coin Fomo'da görünüyor, Pons'ta günde ~6.500 lansman. Fomo coinlerinin %86'sı hiç 10 alıcıya
  ulaşmıyor. 72 saat sonra medyan fiyat ilk fiyatın ~%30'u.
- Fomo coinin küçük bir parçası: Fomo'da 3. alıcı geldiğinde coinin zincirde zaten ~40+ holder'ı var; holder'ların
  %9-20'si Fomo kullanıcısı.
- Ciddi yükselişler var: ilk Fomo fiyatından günde ~44 coin 10x+ yapıyor. 2x'lerin 2/3'ü ilk 30 dakikada geliyor;
  2x yapanlar önce neredeyse düşmüyor (dip medyanı 0,98x).
- Yükselenleri 3. alıcı anında ayıranlar: hızlı, büyük, dağınık alım (işlem başına $, k. alıcıya hız, en büyük
  alıcının payı düşük), henüz satan yok, küçük FDV, lansmana yakınlık; holder tarafında ilk 10 cüzdan payı,
  transfer yoğunluğu, sniper payı (küçük katkı). Ayırmayanlar: geliştirici geçmişi, yeni cüzdan oranı, genel piyasa,
  cüzdan kopyalama.
- Model puanının en iyi %10'u (3. alıcıda, sonraki 72 saatte zirve, fiyat = son 3 alımın medyanı):

| | ≥2x | ≥5x | ≥10x |
|---|---|---|---|
| Bütün coinler | %37 | %14 | %7 |
| Model puanının en iyi %10'u | %54 | %29 | %16 |

- Daha erken an (zincirde 5.–40. curve alıcısı) isabeti artırmıyor; Fomo'da alıcı gelmesi kendisi güçlü bir süzgeç.

### 4.1 Güvenlik ölçümü (1. adım, `scripts/security_study.py`, 2 Ekim)
18 Eylül–1 Ekim, Fomo'da 3. alıcıya ulaşan 7.714 yeni coin (en az 24 saat izlenmiş). Tuzak oranı %3,6 (rug %1,9,
satılamayan %1,7). Pons coinlerinde satılamayan %0 (beklenen; etiket tutarlı).

| Kontrol (3. alıcı anında) | Coin | Tuzak | Diğerleri |
|---|---|---|---|
| Pons değil | 2.371 | %7,6 | %1,8 |
| Fomo'da 2+ farklı satıcı | 945 | %0,4 | %4,0 |
| Nadir kontrat (aynı fonksiyon seti < 5 coinde) | 378 | %15,3 | %3,0 |
| Proxy (yükseltilebilir) | 35 | %31 | %3,5 |
| Sahibi var (owner) | 747 | %11 | %2,8 |
| mint fonksiyonu | 26 | %15 | %3,5 |
| trading aç/kapa fonksiyonu | 54 | %44 | %3,3 |
| Geliştirici 3+/10+ coin | 1.022 / 733 | %2,1 / %2,3 | %3,8 / %3,7 (ayırmıyor) |
| Fomo churn ≥ %40 | 75 | %2,7 | %3,6 (ayırmıyor) |

- Bir Pons dışı launchpad şablonu (53 coin) %23 satılamayan; 342 farklı kontrat şablonu var, 253'ü tek coinlik.
- "trading aç/kapa" coinleri %65 2x görünüyor ama %44'ü tuzak: satılamayan coinin 2x'i anlamsız.
- Fomo'da erken satış olan coinlerde 2x oranı düşük (%13 vs %30): güvenlik değil, 2. adım için not.
- Holder/lansman/likidite/hook (`scripts/security_extra.py`; holder 6.422 coinde ölçülebildi = transfer kaydı
  lansmandan başlayanlar). Pons ve Pons dışı ayrı bakıldı (Pons'ta tuzak %1,8, değilde %8):

| Kontrol | Pons: tuzak (işaretli / diğer) | Pons değil: tuzak (işaretli / diğer) |
|---|---|---|
| İlk 10 cüzdan > %50 | %0,5 / %2,3 | %7,0 / %8,3 |
| Tek cüzdan > %15 | %1,0 / %2,1 | %7,4 / %8,3 |
| Geliştirici > %5 | %2,0 / %2,0 | **%14 / %6,9** |
| Geliştirici ilk aldığının yarısını sattı | %1,8 / %2,1 | %4,1 / %8,6 |
| Bundle > %10 / Sniper > %25 | ayırmıyor | az coin, ayırmıyor |
| Likidite < $1k (Fomo fiyat etkisinden) | %2,5 / %0,9 | %7,4 / %10 (karışık) |
| Hook yok (düz V4 havuzu) | — | **%14,6 / %4,8** |
| Pons hook'u (Pons V2 listesinde olmayan Pons coinleri, 497) | — | **%0 / %12** |
| Başka hook / yükseltilebilir hook | — | %9,1 / %8,4 · %2,9 / %8,7 (ayırmıyor) |

  Klasik rug işaretleri (yoğun holder, bundle, sniper, geliştirici satışı) bu erken anda tuzağı **ayırmıyor**. Ama
  yükselişi ayırıyor: ilk 10 cüzdan > %50 olanlarda 2x %4,8 (diğerleri %31), tek cüzdan > %15'te %15 (%30) → 2. adım.
- **Güven puanı denemesi:** ayıran kontrollerle lojistik model, 26 Eylül öncesiyle eğitildi, sonrasında (2.732 coin)
  sınandı. AUC 0,83. Puan = 100 × (1 − tuzak olasılığı / 0,5):

| Puan | Coin | Tuzak | 2x |
|---|---|---|---|
| 0-49 | 37 | %59 | %40 |
| 50-69 | 16 | %19 | %44 |
| 70-84 | 281 | %7,1 | %30 |
| 85-100 | 2.398 | %1,3 | %26 |

  En çok etki edenler: Pons hook'u ve Fomo'da 2+ satıcı (güven artırır); kontratın sahibi olması, trading aç/kapa,
  başka hook ya da hook yok, nadir kontrat (güven düşürür).
- **Sahiplik düzeltmesi (3 Ekim, kullanıcının `/check` denemesinden):** "sahibi var" iki ayrı grubu karıştırıyordu.
  `0xeb7c0347...` ~1.500 Fomo coininin ortak sahibi (Pons/Doppler hook'lu launchpad coinleri): 572 ölçülen coinde
  tuzak **%0**; başka bir sahibi olan 179 coinde tuzak **%46**; sahipsiz %2,8. Güven modeli ortak sahip hariç tutularak
  yeniden eğitildi (`scripts/trust_export.py`, eski işaretlerle 0,838 = eski model; yeni test AUC 0,845; "sahip"
  katsayısı 1,26 → 2,58). Puan 0-50: tuzak %50 · 70-85: %8,9 · 85-100: %1,9. Raporda ortak sahip ✅.
- **V4 satış simülasyonu (`contracts/V4SellProbe.sol`, `scripts/sell_probe_study.py`, 2 Ekim):** gerçek bir holder'ın
  adresine eth_call state override ile konan program coini V4 havuzuna satıyor (para harcanmaz). Çalışıyor; geçmiş
  blokta sadece dRPC'de (ana RPC eski durumu tutmuyor), canlıda `latest` ile. Bulgu: "satılamayan" etiketli 13 Pons
  dışı coinin **12'si bildirim anında satılabiliyordu**; çoğunda 1 saat içinde satış "çıktı 0" (likidite çekildi = rug),
  2'sinde satış sonradan kilitlendi. Yani bildirim anında honeypot nadir; asıl tuzak bildirimden sonraki ilk saatte
  likiditenin çekilmesi → bildirim anında ancak dolaylı işaretlerle (güven puanı) tahmin edilir. Eleme kuralı
  (honeypot / vergi ≥ %10) yine simülasyonla uygulanır (4. adım).
- **Botta bulunan açık — düzeltildi (3 Ekim):** `checks/contract.py` sadece 45 baytlık EIP-1167 klonu tanıyordu;
  44 baytlık türler (714 coin, 33 asıl kontrat; zincirde görülen `3d3d3d3d363d3d37...`) artık tanınıyor
  (`minimal_proxy_target`, gerçek coinlerde araştırmayla aynı şablon).

### 4.2 Yükseliş ölçümü (2. adım, `scripts/rise_study.py`, 2 Ekim)
18 Eylül–1 Ekim, en az 24 saat izlenmiş yeni coinler. 2x = bildirimdeki son alım fiyatının 2 katı, iki ardışık alımla,
süre sınırı yok. Eğitim 26 Eylül öncesi, test 26 Eylül–1 Ekim (6 gün).
- 2x'e ulaşma (3. alıcıdan): medyan 17 dk, %71'i ilk 1 saatte, %3'ü 24 saatten sonra.
- Bildirim anı: 3. alıcı (527 coin/gün, 2x %26, ilk Fomo işleminden 3 dk sonra) · 5. alıcı (385, %30, 6,5 dk) ·
  10. alıcı (265, %34, 12,5 dk). Aynı sayıda bildirimde model sonuçları benzer (günde ~20-30: %51 / %49 / %47) →
  en erken an olan 3. alıcı kaybettirmiyor.
- Tek tek kriterler (en kötü / en iyi beşte birlik dilimde 2x, test günleri): **güçlü** — lansmandan bu yana dakika
  (%36 / %9, genç coin iyi), 3. alıcıya kadar dakika (%40 / %14, hızlı iyi), son 10 dk alım $ (%16 / %36), işlem başına $
  (%17 / %36), FDV (%18 / %36), toplam alım $, en büyük alım $, son 5 dk alıcı, işlem sayısı (az iyi), havuz derinliği,
  ilk 10 cüzdan payı (%22 / %9), satış $ payı, ilk alıcılardan satanlar, satıcı sayısı, ilk alımdan bu yana fiyat,
  zirveden uzaklık; **orta** — en büyük cüzdan payı; **etkisiz** — geliştirici geçmişi/payı, akıllı cüzdan, saat, sniper,
  yeni cüzdan oranı, tekrar alım, en büyük alıcının payı, piyasanın genel hareketi.
- Hepsi birlikte (her gün önceki günlerle eğitilen model, sadece o gün bilinen 2x'lerle): en iyi %10 → günde 42
  bildirim, 2x %46 (±6) · en iyi %5 → 21, %51 (±9) · en iyi %2 → 8, %57 (±14) · en iyi %1 → 3, %58 (±22). Taban %24.
  Holder kriterleri (ilk 10 cüzdan, en büyük cüzdan, derinlik) 1-5 puan katıyor. 6 test günü az; üst dilimlerde hata
  payı büyük.

### 4.3 Genişletilmiş veri ve simülasyon (3. adım, 2 Ekim akşam)
- 3-17 Eylül boşluğu indirildi (`data_merge.py --fill`): 19,2 milyon işlem, 3 Eylül–1 Ekim aralıksız, 27.265 yeni coin.
  Lansman zamanları boşluk doldurulunca işlemlerden yeniden hesaplandı (eski interpolasyon 6-18 dk kaymıştı; yeni
  boşluk doldurulursa aynısı yapılmalı). 4 Eylül 13:08'de 9 dk işlem yok (Fomo duruşu ya da kayıp, önemsiz).
- **Piyasa soğuyor:** Fomo hacmi Eylül başında günde $280-500M, Eylül sonunda ~$50M. Seçimsiz 2x oranı haftalık
  %31 → %30 → %28 → %26.
- Model (17 kriterden 15'i; holder kriterleri RPC kısıtlaması yüzünden bu turda yok), 10 Eylül–1 Ekim, 22 test günü:
  en iyi %10 → günde 69 bildirim, 2x %50 (±3) · %5 → 33, %52 (±4) · %2 → 14, %55 (±6) · %1 → 8, %58 (±7).
- Kriterler büyük veride: alım $ (son 10 dk, işlem başı, toplam, en büyük), 3. alıcıya hız, fiyat yükselişi, zirveden
  uzaklık güçlü; satış payı/satıcılar, derinlik, son 5 dk alıcı, geliştirici coin sayısı orta; lansman yaşı ilk
  haftada etkisiz ama sonraki günlerde tutuyor; FDV tutmuyor (arz verisi eksik: boşluk döneminde %61).
- **Sızıntı düzeltmesi (2 Ekim gece, ölçüm kuralı 10):** arz sadece 20+ işlemli coinler için çekildiğinden FDV'nin boş
  olması "coin ölecek" demekti. Düzeltilince model: en iyi %50 → 2x %36 (önce %44) · %10 → %46 (%50) · %5 → %50 (%52)
  · %2 → %58 · %1 → %57 (seçici eşikler sağlam). FDV gerçekten güçlü bir kriter (yüksek FDV → daha çok 2x).
- **Simülasyon (`trade_sim.py`), sızıntısız:** 22 günlük bileşik sonuç yanıltıcı; dürüst görünüm hafta hafta, kasa her
  hafta $1.000'dan, 30 sn gecikme, "iz" kuralı, **masraflı** (sızıntılı eski tablo sıcak haftada 10x gösteriyordu):

| Seçim | 10-16 Eylül | 17-23 Eylül | 24-30 Eylül |
|---|---|---|---|
| En iyi %10 (günde ~69) | 0,76x | 0,27x | 0,47x |
| En iyi %5 (~34) | 0,77x | 0,95x | 1,06x |
| **En iyi %2 (~14)** | **1,10x** | **1,11x** | **1,65x** |
| En iyi %1 (~7) | 1,08x | 0,86x | 1,32x |

  En iyi %2'de: 2x %53, %50 zarar-kes %36. Beklenen: haftada yaklaşık **+%10-65**, hedef 2x değil. Çok bildirim
  masrafta eriyor. Holder kriterleri (transfer verisi) henüz eklenmedi.

### 4.4 Farklı açılar (3 Ekim gece; kullanıcı: kâr yetersiz, "farklı gözle bak"; sıra A → B → D → C)
- **A. Modele işlemin net getirisini öğretmek (`scripts/profit_study.py`): işe yaradı.** Etiket: kullanıcının kuralları,
  30 sn gecikme, $20'lık işlem, komisyon + kayma; eğitimde test günü başladığında açık olan işlem o anki fiyatla
  değerlenir. Son fiyat = son 5 işlemin ortancası (tek bozuk satış fiyatı açık pozisyonu 100x'e kadar şişiriyordu).
  Hafta hafta, $1.000, masraflı (10-16 / 17-23 / 24-30 Eylül):

| Model, seçim | Günde | 2x | Haftalar | En iyi %1 işlem hariç, 22 gün |
|---|---|---|---|---|
| 2x modeli, en iyi %2 | 14 | %51 | 0,83 / 1,02 / 1,15x | 0,51x |
| kâr>0 modeli, en iyi %2 | 16 | %41 | 1,44 / 1,40 / 1,05x | 0,82x |
| **getiri modeli, en iyi %2** | 17 | %33 | **1,67 / 4,04 / 1,35x** | **1,42x** |
| **getiri modeli, en iyi %1** | 9 | %35 | **1,85 / 4,36 / 1,39x** | **1,80x** |

  Getiri modeli daha az 2x seçiyor ama gecikmeye dayanıklı, büyük kazananları seçiyor; işlemlerin ~%70'i zarar
  (piyango). **Kapasite sınırı:** kasa büyüyünce sığ havuzlarda kayma kârı yiyor (22 gün bileşik ≈ 1,7-2,3x).
- **B. Piyasa ısısı filtresi: işe yaramadı.** Üç tanım (son 24 saatte 1 saat içinde 2x oranı, son 6 saat Fomo hacmi,
  son 6 saat yeni coin sayısı; eşik önceki 7 günün ortancası): sıcak/soğuk anlarda ortalama getiri aynı ya da ters.

- **D. Yeni kriterler: işe yaradı.** `winner_study.py`'ye eklendi: son 60 sn alıcı ve alım payı, aynı blokta alım
  (bot), <$20 alım payı, ilk 3 alıcının daha önce ilk alıcısı oldukları coinlerde 1 saatte 2x oranı (o coinin sonucu
  1 saat sonra bilinir; `rise_study.add_history`), geliştiricinin önceki coinlerinde aynı oran. Tek tek: küçük alım
  payı (%37 / %25), ilk alıcı geçmişi (%26 / %37), son 60 sn alım payı güçlü. Çıkarma testi (en iyi %1'de 2x): eski
  15 kriter %59 → hepsi %68; ilk alıcı geçmişi ~4 puan katıyor; geliştirici geçmişi negatif → çıkarıldı (20 kriter).
  Kâr (masraflı, $1.000, 30 sn, 2x modeli):

| Seçim | Günde | 2x | Kârlı | Haftalar | 22 gün kesintisiz | En iyi %1 işlem hariç |
|---|---|---|---|---|---|---|
| **En iyi %2** | 15 | %59 | %46 | **2,30 / 5,00 / 1,64x** | 5,65x | 4,36x |
| En iyi %1 | 7,5 | %65 | %52 | 2,09 / 4,42 / 1,57x | 6,32x | 5,15x |

  D ile 2x modeli getiri modelini geçti (getiri en iyi %2: 2,38 / 5,64 / 1,27x, %1 hariç 2,16x).

- **C. Farklı giriş anları (`profit_study.py ... k`, `wave_study.py`):** en güncel hafta 24-30 Eylül, masraflı, $1.000,
  30 sn; 3 hafta = 10-16 / 17-23 / 24-30 Eylül:

| An, seçim (en iyi model) | Günde | 2x | Kârlı | 3 hafta | %1 hariç 22 gün |
|---|---|---|---|---|---|
| 3. alıcı, 2x modeli %2 | 15 | %59 | %46 | 2,30 / 5,00 / 1,64x | 4,36x |
| **5. alıcı, 2x modeli %5** | 25 | %51 | %41 | 2,23 / 4,04 / 2,23x | 2,30x |
| **5. alıcı, 2x modeli %2** | 10 | %61 | %51 | 2,58 / 4,95 / 1,66x | 4,21x |
| 10. alıcı, 2x modeli %2 | 7,5 | %61 | %53 | 1,72 / 4,45 / 1,27x | 4,04x |
| İkinci dalga, 2x modeli %2 | 3 | %53 | %49 | 0,91 / 1,13 / 1,21x | 1,19x |

  5. alıcı en iyi; ikinci dalga zayıf (bırakıldı). **Uyarı:** bu gece çok sayıda varyant aynı 22 test gününde
  karşılaştırıldı → en iyiyi seçmek şansı da seçer. Son sınav seçimde kullanılmamış yeni günlerde yapılmalı (2 Ekim
  sonrası; etiketler 24 saat sonra belli). Holder kriterleri (transfer indirmesi yavaş) hâlâ eklenmedi.

### 4.5 6. adım fizibilitesi: Fomo'nun Solana tarafı (3 Ekim)
- Fomo her Solana işlemini tek cüzdanla imzalayıp gas'ını ödüyor: `AgmLJBMDCqWynYnQiPCuj9ewsNNsBJXyzoUhD9LJzN51`
  (ücret hesabı `HrTf9CzXR1dRH4Sof5QrpmGWwpwAf3qZzwCsEjQpXcSq`; Bitquery'nin FOMO API belgesi). İşlemlerin çoğu DFlow
  agregatöründen geçiyor. Hacim: günde ~0,9-1,2 milyon işlem (Robinhood Chain'in ~4 katı).
- **Ücretsiz canlı erişim çalışıyor** (`scripts/solana_probe.py`): genel Solana websocket'inde
  `logsSubscribe(mentions=[fee payer])` her Fomo işleminin loglarını anında veriyor (~670/dk). pump.fun TradeEvent
  loglarda çözülebilir: coin, SOL, miktar, alım/satım, kullanıcı, zaman. Tek tek `getTransaction` gerekmez (genel RPC
  buna yetmez).
- 1 dk örnek dağılımı: PumpSwap (mezun pump.fun coinleri) %53 · pump.fun curve (yeni coinler) %10 · Meteora %10 ·
  Raydium %3 · diğer %24. PumpSwap olayları da aynı yöntemle çözülebilir.
- Geçmiş veri ücretsiz toplu olarak yok (Bitquery/Helius ücretli ya da kısıtlı; Dune ücretsiz hesapla mümkün ama
  gecikmeli). Yol: şimdiden canlı toplamaya başlamak; ~1 hafta sonra Robinhood'daki aynı araştırma.
- **Toplayıcı (`rhscanner/solana.py`, sunucuda systemd servisi `fomosol`, DB `~/Coin/solana.db`):** websocket'ten
  gelen her Fomo işleminden pump.fun curve `TradeEvent` (coin, SOL, miktar, alım/satım, kullanıcı, zaman, curve'ün
  sanal rezervleri → fiyat) ve PumpSwap `BuyEvent`/`SellEvent` (havuzun coini `getAccountInfo` ile bir kez okunur)
  kaydedilir; Meteora/Raydium/diğer sadece dakikalık sayımda (`stats`). SOL/USD 5 dk'da bir (CoinGecko). Tuzaklar:
  u64 tutarlar SQLite tamsayısına sığmıyor → REAL; Anchor olay adı başka programlarda da aynı (aynı ayırt edici) →
  olay sadece o an çalışan program pump.fun/PumpSwap ise alınır (ilk denemede curve satırlarının %7'si başka
  programdandı, tarihleri bozuktu). Hacim: ~570 bin satır/gün, ~200 MB/gün ham SQLite.
- **Sunucudan araştırmaya veri (3 Ekim):** her gece 00:20 UTC `fomosol-export.timer` biten günleri
  (`rhscanner/solana_export.py`) `veri` dalına `solana/<gün>/` altına gönderir (6 saatlik `trades_<ss>.csv.gz`
  parçaları, ~50-65 MB/gün; `stats`, `sol_price`, `pools`). Token: `.env`'de `VERI_GITHUB_TOKEN` (kullanıcı kendisi
  koydu; sadece bu depo, Contents yazma). Klon sığ ve dosya içeriksiz, sadece yeni dosyalar eklenir. Okuma:
  `python scripts/solana_import.py /tmp/veri sol.db`. Elle deneme: `.venv/bin/python -m rhscanner.solana_export
  solana.db --check`.
- **Eksikler tamamlandı (3 Ekim, A5):** olaylardaki başka alanlar canlı veriyle doğrulandı (sanal − gerçek rezerv =
  tam 30 SOL / 279,9M token): curve işlemlerinde gerçek rezervler (`rsol`, `rtok`; rtok 0 = curve doldu, mezuniyet)
  ve geliştirici (`creator`); PumpSwap işlemlerinde havuzun SOL/coin rezervi (likidite, fiyat) ve coin geliştiricisi.
  Yeni `mints` tablosu: geliştirici, Fomo'da ilk görülme, **oluşturulma anı** (coin adresinin en eski işlemi = Create;
  `getSignaturesForAddress`, ücretsiz RPC 429 verdiği için arka planda 1,2 sn arayla, en çok 3 sayfa; yarıda kalırsa
  `older_than`), curve'ün boşaldığı an, `curve` (Fomo'da curve'de görüldü mü). Havuzlar da oluşturulma anı alır
  (mezuniyet). Öncelik: curve'de görülen coinler, sonra onların havuzları. Hız ~17 sorgu/dk (~24 bin/gün).
  İlk gözlem: Fomo'da curve'de işlem gören coinlerin bir kısmı dakikalar, bir kısmı aylar önce oluşturulmuş →
  "yeni coin" tanımı oluşturulma anından yapılmalı. 3 Ekim öğleden önceki işlemlerde rezerv sütunları boş.
  Holder dağılımı henüz yok (Solana'da her coin için ayrı sorgu gerekir; araştırmada ihtiyaç çıkarsa).
  Araştırma kuralları (§6) aynen geçerli.

### 4.5b 6. adım ön incelemesi: BNB ve Base (3 Ekim, §0 A7)
- **Fomo üç EVM zincirinde de aynı iki kontratla, aynı adreste ve aynı olayla çalışıyor** (entry `0xccc88a9d...`,
  executor `0xb92fe925...`, olay `0xafbab204...`): Robinhood'daki okuma kodu (`fomo.py parse_fomo_logs`) nakit
  token listesi değişerek kullanılabilir (Base: USDC `0x833589fc...` + ETH; BNB: USDC `0x8ac76a51...` + BNB).
- **BNB:** ~139 Fomo işlemi/dk (15 dk örnek; Robinhood ~67/dk, Solana ~600/dk), 15 dk'da 804 farklı alıcı, 123 coin.
  Coinlerin çoğu (90'ın 63'ü) "…7777" adresli = **flap.sh** launchpad'i (mezunlar PancakeSwap v2'de), az sayıda
  four.meme ("…4444"). **Geçmiş veri ücretsiz değil**: publicnode sadece son saatler (eskisi 403), 48.club ~1 gün,
  dRPC hemen 429, diğerleri getLogs vermiyor / 25 blok sınırı. → pump.fun gibi **şimdiden canlı toplama** gerekir
  (publicnode, adres filtresiyle son bloklar).
- **Base:** ~16 Fomo işlemi/dk (1 saat örnek; Robinhood'un ~1/4'ü), saatte ~460 alıcı, ~90 coin; havuzlar
  Uniswap V4 ve Aerodrome. **Geçmiş veri ücretsiz** (`mainnet.base.org`, 30 gün önce dahil, 500 blokluk sorgu 0,5 sn)
  → Robinhood gibi hemen indirilip araştırılabilir; ama havuz küçük.
- **İlk gece gönderimi (4 Ekim 00:23-00:28 UTC, A6/D11):** üçü de `veri` dalında. pump.fun 3 Ekim: 526.486 işlem
  (07:09-23:59, eksik saat yok), 4.011 curve + 3.671 PumpSwap coini; dakikalık sayımla karşılaştırma: curve işlemlerinin
  %100'ü, PumpSwap'ın %99,9'u kaydedilmiş (D11: kayıp önemsiz). `mints` 7.536 coin (geliştirici 6.070; oluşturulma anı
  3.380, yarıda kalan 3.195; havuz oluşturulma 162/4.435 — havuz aramaları sırada). BNB: 85.307 Fomo işlemi
  (13:24-23:59, 15 dk'dan uzun boşluk yok, yeniden başlatma dahil), 5.271 flap.sh lansmanı. Robinhood (botun gördüğü):
  92.379 işlem (15:03-23:59, boşluk yok, satışların %99'unda $). Parquet arşivi 3 Ekim 08:14'te bitiyor → 08:14-15:03
  boşluğunu `retrain.py` zincirden indirir.
- **BNB toplayıcı (3 Ekim, kullanıcı "evet"; `rhscanner/bnb.py`, sunucuda `fombnb`, DB `~/Coin/bnb.db`):** 4 sn'de bir
  publicnode'dan son bloklar (adres filtreli getLogs, 400 blokluk parçalar): Fomo olay ayakları (`fomo`), executor'a
  giden USDC (`usdc_in`, satış tutarı), **flap.sh lansmanları** (`launches`: portal `0xe2ce6ab8...` TokenCreated =
  zaman, yaratıcı, sıra no, coin, ad, sembol; bir Fomo coininin mint işleminden bulundu; 10 dk'da ~300 lansman). Blok
  zamanı iki head arasında doğrusal (BNB ~0,45 sn/blok). Ücretsiz düğüm ~1 saat log tuttuğu için toplayıcı 1 saatten
  uzun durursa o boşluk kaybolur. Canlı denemede dakikada 144-252 Fomo işlemi, 24-45 flap.sh lansmanı; 403 yok.
  Gece gönderimi `veri` dalına `bnb/<gün>/` (~61 MB/gün). Okuma: `scripts/solana_import.py /tmp/veri bnb.db --chain bnb`.
- Güvenlik tarafı zincire göre değişir (flap.sh/four.meme şablonları, PancakeSwap/Aerodrome havuzları için satış
  simülasyonu yeniden yazılmalı).

### 4.5c pump.fun ilk ölçüm (4 Ekim, §0 A8 ön çalışma; sadece 3 Ekim'in ~16 saati → yön gösterir, kesin değil)
`scripts/pump_study.py` (winner_study'nin pump.fun karşılığı, aynı ölçüm kuralları): Fomo'da ilk işlemi curve'de olan
yeni coinler, k. farklı Fomo alıcısı anı, o anki fiyat = o alımın USD/token fiyatı (SOL/USD saatlik), sonuç bütün sonraki
Fomo işlemlerinden (curve + PumpSwap). Tuzak = 1 saat içinde fiyat bildirimin %10'una iner, öncesinde 2x yok.

| An | Coin (günde) | 1 saatte 2x | 6 saatte 2x | 1 saatte tuzak | Mezun olan | Yaş medyan |
|---|---|---|---|---|---|---|
| 3. alıcı | ~1.950 | %20,4 | %22,6 | %6,1 | %21 | 3,4 dk |
| **5. alıcı** | **~1.520** | **%22,5** | **%25,6** | **%8,0** | %26 | 4,2 dk |
| 10. alıcı | ~1.090 | %22,6 | %24,3 | %13,2 | %37 | 5,9 dk |

- Havuz Robinhood'un ~5 katı (5. alıcıda günde ~1.500 coin ↔ ~300-385), 2x oranı benzer, tuzak ~2 katı.
- İlk Fomo işleminde coinin yaşı medyan 1,6 dk; %10'u 1 günden eski (sonradan canlanan) — onlarda 2x %26, tuzak %4
  (yenilerde %20 / %10).
- **Mezuniyet çöküşü:** piyasa değeri / curve doluluğu en yüksek beşte birlikte (mezuniyete yakın, ~$38k+) 1 saatte tuzak
  **%39-44** (diğer dilimlerde %0-1). Ölçüm hatası arandı: fiyat birimi mezuniyet geçişinde sürekli, PumpSwap işlem
  fiyatları havuz fiyatıyla tutarlı (yarısının altında işlem %0) → çöküşler gerçek (havuz fiyatı başlangıcın %1'ine).
- Tek kriterler (5. alıcı, 1 saatte 2x, en düşük → en yüksek beşte bir): ilk alımdan bu yana fiyat %19 → %31,
  5. alıcıya süre %26 → %15 (hızlı iyi), son 10 dk alım $ %19 → %29, son 60 sn alıcı %16 → %26; piyasa değeri ve
  curve doluluğu orta dilimde en iyi (%34-35) ama en üstte tuzak. Büyük alım $ tuzağı düşürüyor (%16 → %2).
- Sınır: sadece Fomo işlemleri görülüyor; geliştiricinin / bundle'ın Fomo dışı satışları ancak fiyattan görünür.
  Holder sorgusu (`getTokenLargestAccounts`) ücretsiz Solana RPC'de hem buradan hem sunucudan hep 429; bütün pump.fun
  işlemlerini dinlemek dakikada ~13.600 mesaj / 20 MB (günde ~29 GB, 1 GB'lık sunucu için ağır); Helius ücretsiz planı
  kayıt ister. **Kullanıcı kararı (4 Ekim): pump.fun'da holder verisi yok, fiyat + Fomo akışı kriterleriyle devam.**

### 4.5d pump.fun yükseliş modeli, ilk walk-forward (8 Ekim, §0 A8, 2. adımın ilk denemesi)
Veri: `veri` dalı `solana/` 3 Ekim 07:09 – 7 Ekim (3,47 milyon Fomo işlemi; tek boşluk 7 Ekim 11:14, 8 dk).
`pump_study.py` → 27.947 yeni coin; 5. alıcıda ~1.280 an/gün (Robinhood'da şu an ~190). `scripts/pump_rise.py`:
her test günü (5/6/7 Ekim) önceki günlerle eğitilen model (botun ayarları, 20 kriter), seçim = günün en iyi %2 / %5'i.
Sadece en az h saat izlenmiş anlar (vurmuş/vurmamış fark etmez).

| 5. alıcı | 1 saatte 2x | 6 saatte 2x | 1 sa tuzak | mezun |
|---|---|---|---|---|
| hepsi | %24,1 | %25,8 | %4,0 | %25 |
| en iyi %5 (günde ~60) | %39,9 | %45,4 | %3,7-6,2 | %48-50 |
| **en iyi %2 (günde ~25)** | **%40,3** | **%39,4** | %6-7 | %47-50 |
| en iyi %1 | %44,4 | %27,3 | %6-9 | %49-53 |

- Model işe yarıyor (en iyi %2-5'te 2x oranı ~1,6-1,8 katı) ama **Robinhood'dan zayıf**: orada en iyi %2'de 1 saatte 2x
  %54-60, süresiz %64-71. → "En az Robinhood kadar iyi" hedefi henüz tutmuyor. Buna karşılık seçim sayısı ~7 katı
  (günde ~25), kasa büyümesi seçim sayısına bağlı (§0 A4).
- En etkili kriter **piyasa değeri** (sonra curve doluluğu, geliştiricinin önceki coinleri, son 60 sn alım payı). Model
  mezuniyete yakın coinleri seçiyor (seçimlerin ~%50'si mezun oluyor, hepsinde %25) — 7 Ekim'de en iyi %2'de tuzak
  %18-25 (mezuniyet çöküşü, §4.5c). Tuzak/mezuniyet riski ayrıca ele alınmalı.
- Sınırlar: 3 test günü, ~70 seçim; ilk test günü 2 günlük veriyle eğitildi. Günler eklendikçe tekrarlanacak.
- **Mezuniyet ayrımı (8 Ekim, kullanıcı "1 ile başla"):** tuzakların %85'i mezun olan coinlerde; 5. alıcı anındaki
  curve doluluğuna göre (hepsi): %70-80 → 1 sa 2x %34 / tuzak %0; %80-90 → %33 / %2; **%90+ → %31 / %36**. Aynı eşik
  sadece ilk iki günde de görülüyor (%85-90 tuzak %6, %90-95 %19, %95+ %59) → sonradan uydurulmuş değil.
  `pump_rise.py --max-curve 90` (doluluğu %90'ı aşan coinler eğitimden ve seçimden çıkar; bilinmeyen kalır), 1 sa 2x
  hedefli model, walk-forward: **en iyi %2 → 2x %46,9, tuzak %0** (önce %40,3 / %6,9), gün gün %45-48 (kararlı),
  günde ~21 seçim; en iyi %5 → %40,1. %85 eşiği daha kötü (%40,0). 6 saat hedefli model daha zayıf (en iyi %2 %33,9;
  1 saat hedefli modelin seçimleri zaten 6 saatte de en az %47). → Robinhood'la fark daraldı (%47 ↔ %54-60) ama
  kapanmadı.
- **Simülasyon (8 Ekim, `scripts/pump_sim.py`, 3. adımın ilk denemesi):** aynı seçimler (en iyi %2, 5-7 Ekim, 3 saat
  izlenmiş 62 seçim), Robinhood'daki işlem: 30 sn geç, Fomo komisyonu (en az $0,95) + pump.fun ücreti %1,25 + kayma,
  kasanın %4/%2/%1'i. **Çıkış değeri burada zincir gerçeği:** her curve olayı curve'ün işlem sonrası rezervlerini
  taşıyor (Fomo dışı işlemler dahil) ve curve'den likidite çekilemez (PumpSwap'ta kayıtlı rezervler işlem fiyatlarının
  ~%10 altında, iki yönde de → orada işlemin kendi fiyatı). 3. saatte elde kalanların son Fomo işlemi medyan 91 dk
  önce; sonraki işlem fiyatı medyan aynı (0,98) → "temkinli" değer farkı küçük.
  - Sonuç **kârsız**: 5x'te hepsi, 3 sa (Robinhood'da seçilen kural) **0,81x** (gün gün 0,73 / 0,99 / 1,14; 5x'e 62'nin
    10'u ulaştı, %16 — Robinhood'da %36); 2x'te hepsi, 1 sa 0,85x; 3x/10x hedefler 0,70-0,80x; Robinhood'un şimdiki
    kuralları 1,21x ama tek işlemin şansı (en iyisi hariç 0,75x).
  - Neden: seçimler hızlı yükselip hızlı çöküyor — 1 saatteki zirve medyan 2,0x, 3. saatte değer medyan alış
    fiyatının **0,20 katı**. İşlem başı ortalama ~1,06x (2x'te hepsi: 1,08x), masraf bunu siliyor; asgari komisyon
    olmasa bile 0,93-0,95x.
  - Sınırlar: 3 gün, 62 seçim; model 2-4 günle eğitildi; Fomo'nun Solana komisyonu bilinmiyor (Robinhood'unki varsayıldı).
- **Yeni günlerle tekrar (9 Ekim, 5,7 gün; test 5-8 Ekim):** en iyi %2'de 1 sa 2x %36,9 (8 Ekim %10,5'e düştü), tuzak %0,
  günde ~21 seçim. Simülasyon (81 seçim) yine **kârsız**: 5x kuralı **0,69x**, 2x'te hepsi 1 sa 0,58x, Robinhood'un
  şimdiki kuralları 0,94x (en iyi işlem hariç 0,57x). En iyi %5 (195 seçim) daha kötü (0,13-0,49x).
  - **Alternatifler (anlaşıldığı gibi):** düşük hedef + kısa süre (1,3x / 1,5x / 2x, 10 dk – 1 sa): 0,59-0,67x;
    işlem başı ortalama 0,84-0,92x, yani **pump.fun ücreti dahil brüt bile zararda** (yükselen çok ama düşenler sert
    düşüyor). **3. alıcı anı** daha kötü (111 seçim, 0,19-0,52x). Kalan deneme: kâr hedefli model.
  - **Kâr hedefli model (9 Ekim, kullanıcı "7 a", `scripts/pump_profit.py`):** her 5. alıcı anının (5.963, curve ≤ %90)
    üç satış kuralıyla işlem sonucu (Fomo komisyonu öncesi; ortalama 0,78-0,81x — anların çoğu zararla biter), model
    2x yerine bu sonuca göre eğitildi (regresyon, walk-forward). En iyi %2 (82 seçim, 5-8 Ekim): 5x kuralı **0,71x**
    (2x modeli 0,67x), 2x'te hepsi 1 sa 0,74x (0,57x), 1,5x 1 sa 0,60x (0,65x); tahmin ↔ gerçek sıra korelasyonu
    0,10-0,20. → Biraz daha iyi seçiyor ama **hâlâ kârsız**. pump.fun'da 5. Fomo alıcısı anındaki Fomo akışı + fiyat
    kriterleriyle (30 sn gecikme, Robinhood'daki masraf varsayımıyla) kâr edilemiyor.

### 4.5e pump.fun strateji laboratuvarı ve tüm-pazar verisi (9 Ekim akşamı, §0 A8 yeniden açıldı)
Önceki pump.fun denemeleri tek bir giriş anına bakıyordu (yeni coinde 5. Fomo alıcısı). Bu kez **her coin, her an**:
`scripts/pump_lab.py build` → Fomo'nun Solana'da işlem gördüğü her coinde 10 dakikalık her dilimin ilk Fomo alımı bir
"an" (curve + mezun PumpSwap coinleri; PumpSwap Fomo hacminin ~%86'sı, daha önce hiç incelenmemişti). 3 Ekim 19:00 –
8 Ekim: **178.383 an, 32.144 coin**. Her anda sadece o ana kadarki Fomo verisinden özellikler (yeni Fomo alıcıları ve
alım/satım $'ı 5/15/60 dk, fiyat değişimi 5/15/60/240 dk, 24 sa zirveden uzaklık, piyasa değeri, curve doluluğu,
mezun mu / ne zamandır, yaş) ve 144 çıkış kuralının sonucu (hedef 1,3-5x, zarar-kes %25/%50, zirveden %30 iz, süre
15 dk – 24 sa). Kullanıcının işlemi: alış ve satış 30 sn geç, $50, Fomo komisyonu max($0,95, %0,5) her yön, curve
ücreti %1,25 / PumpSwap %0,30, fiyat etkisi. **Veri temizliği:** SOL dışı bir tokenle eşleşen PumpSwap havuzları
çıkarıldı (dolar tutarlarını 5 kat şişiriyordu).
- **Rastgele an zararda:** en iyi çıkış kuralı masrafsız ~1,00x, masraflı ~0,92x; 24 saat tutmak masrafsız 0,84x.
- **Walk-forward model** (gradient boosting, her gün önceki günlerle eğitildi), günün en iyi %0,5'i (~80-130 işlem/gün,
  coin başına günde bir): iyimser fiyatla (Fomo işlemleri arasındaki fiyat değişmemiş sayılır) 1,5x'te sat / %25
  zarar-kes / 1 sa → 1,04 / 0,98 / **1,10 / 1,09x** (5-8 Ekim; ortanca 7-8 Ekim 1,30-1,42); **temkinli fiyatla** (alışta
  çevredeki iki Fomo işleminin yükseği, satışta düşüğü) **0,98-1,08x** → avantaj belirsiz, masrafla aynı büyüklükte.
- **Model ne seçiyor:** mezuniyetin hemen çevresi — ilk PumpSwap işleminden ortanca ~7 dk sonra ya da curve %86 dolu,
  fiyat son 15 dk'da yükselmiş (ortanca +%32), az Fomo alıcısı. pump.fun'un tüm-pazar mumlarıyla bağımsız kontrol (40
  seçim): çoğu 1 saat içinde 1,3-8x yapıp **aynı saatte ~%0,4'e çöküyor** (pompala-çek, Robinhood'daki riskli
  seçimlerin aynısı, §4.8) → kazanç hızlı satıştan; çöküş saniyeler içinde ve Fomo işlemleri arasında kalıyor, bu
  yüzden Fomo verisiyle satış fiyatı ölçülemiyor. Fiyatlar mumlarla birebir (oran 1,00), 40'ın 4'ünde bizim curve
  fiyatı 5-8 kat farklı (incelenecek).
- **Basit kural** (mezuniyetten ≤ 6 dk, 15 dk'da +%40, 1,5-2x'te sat): temkinli fiyatla 0,80-0,93x ve günden güne
  kötüleşiyor (1,26 → 0,80x) → hayır.
- **"Dar havuz" ölçüldü:** örnek coinlerde Fomo, coinin tüm hacminin **%3-6'sını** görüyor ($3,6-6,5 bin ↔ $82-224 bin).
- **Tüm-pazar verisi ücretsiz (pump.fun'un kendi API'si, anahtar yok):** `swap-api.pump.fun/v2/coins/<mint>/candles`
  (1 dk OHLCV + $ hacim, ölü bir coinin bütün hayatı tek istekte, en çok 1000 mum; fiyatlar bizimkiyle 1,000),
  `.../trades` (her cüzdanın işlemi: zaman, alım/satım, cüzdan, curve/PumpSwap, SOL, $, miktar; sayfa 100 işlem,
  ~1 istek/sn'den hızlısı 429; cursor `<slot>-<ms>` ile geçmişin istenen anına doğrudan gidilir),
  `frontend-api-v3.pump.fun/coins?sort=created_timestamp` (yeni coin listesi). `scripts/pump_fetch.py`: seçilen
  coin/pencerelerin bütün işlemleri, kaldığı yerden devam eder. **Başlatıldı (9 Ekim akşamı):** 3-8 Ekim'de Fomo'nun
  gördüğü 3.049 mezuniyet, mezuniyetten 15 dk önce – 60 dk sonra (en yeni günlerden başlayarak).
- **Kullanıcı (9 Ekim akşamı):** tutar önemli değil ($100-1.000/işlem); önemli olan kârlılığa **inanmak**, kasa ona göre.
- **Tüm-pazar mumlarıyla mezuniyet testi** (`pump_lab.py grad`; 3.049 mezuniyetin pump.fun mumu, uzun yaşayan ~100 coin
  için GeckoTerminal — pump.fun mumu son 1.000 aktif dakikayla sınırlı, yoksa kazananlar düşerdi). Anlar mezuniyetten
  (Fomo'nun gördüğü ilk PumpSwap işlemi) 3 saat sonrasına kadar her dakika; sinyal dakika kapanışında, alış sonraki
  dakikanın kapanışında, satış tetiklenen dakikadan sonrakinin kapanışında (temkinli, ~1 dk gecikme). Taze havuz SOL
  tarafı ortanca **~$8.500** (piyasa değeri ~$54 bin) → **$1.000'lık işlem yön başına ~%12 fiyat etkisi**, $100 ~%1,2.
  Mezuniyet anında almak $100'da ortalama 0,74-0,77x (hemen sonra çöküş). 3 aile × ~20 bin kural (hayatta kalan
  momentum, çöküş sonrası dip, hacim patlaması; 7-8 Ekim dokunulmadı): eğitim günlerinde **hiçbiri > 1** (en iyi ~0,98x).
  **Uygulamada bekleyen satış emri** varsayımıyla (hedef dakika içinde görüldüğü an hedeften, zarar-kes seviyeden)
  yine hiçbiri > 1 → sorun satışta değil girişte: insan hızında (≥ 30-60 sn) mezuniyet sonrası avantaj yok.
- **Büyük coinler, $1.000, saatlerce tutma** (Fomo verisi; büyük coinlerde Fomo işlemi sık, fiyat güvenilir): ilk
  bakışta model en iyi %5'i 1,03-1,26x ama seçimler veri hatası (o anda ilk kez görülen, piyasa değeri yanlış ölçülen
  standart dışı havuzlar; %10'u sıfır). Gerçek büyük coinlerle (≥ 1 gündür işlem, 50+ Fomo alıcısı, pump.fun) rastgele
  0,95x, model 0,94-1,26x ama günde 3-20 işlem ve tutarsız → kanıt yok. O hafta büyük memecoinler genel düşüşte.
- **Sonuç (9 Ekim):** pump.fun'da insan hızında (Fomo'dan elle alım-satım) dört yaklaşımda da sürekli kâr yok: yeni
  coin curve'ü (§4.5d), mezuniyet çevresi (Fomo verisi ve tüm-pazar mumları), büyük coinler. Görülen tek avantaj
  saniyeler içinde (mezuniyet pompası → dakikalar içinde çekilme). Robinhood'da çalışmasının muhtemel nedeni: orada
  Fomo pazarın büyük kısmı ve bot rekabeti az; pump.fun'da Fomo hacmin %3-6'sı ve pazar botların.
- **Tam veriyle düzeltme (9 Ekim gece):** yukarıdaki "hiçbiri > 1" sonucu eksik veriyle alınmıştı. pump.fun mumu son 1.000
  aktif dakikayla sınırlı olduğu için uzun yaşayan 268 coin (kazananlar) dışarıda kalıyordu; GeckoTerminal'den eklenince
  (iki kaynak aynı dakikada %0,27 farkla örtüşüyor, zaman kayması yok) 3.043 mezuniyet, 526 bin an. 26.400 kuralın
  491'i eğitimde (3-6 Ekim) > 1, bunların %68'i sınavda (7-8 Ekim) da > 1 (eğitimde ≤ 1 olanlarda %3) → kalıcı bir etki.
  Hepsi aynı aileden: **hacim patlaması** — mezuniyetten sonraki 3 saatte piyasa değeri ≥ $300 bin, son 5 dk'da ≥ $100
  bin hacim, fiyat 5 dk'da ≥ %10 yukarı → al, **5 dk sonra sat** (1,5x hedef / %15 zarar-kes nadiren devreye giriyor).
  Coin başına ilk sinyal, günde ~17 işlem. Her gün yeniden eğitilen genel model (15 dk – 1 sa satış) avantaj bulmadı;
  etki sadece birkaç dakikalık.
- **Sağlamlık (`pump_lab.py grad ... <gecikme>`):** 1 dk gecikme (alış ve satış), $100: işlem başı **1,13x** (en iyi işlem
  hariç 1,08x), 6 günün 5'i > 1 (0,97 / 1,20 / 1,02 / 1,04 / 1,40 / 1,08); $300 1,11x (1,07x); $1.000 1,05x (1,00x, fiyat
  etkisi). Tutma 3-15 dk benzer (1,08-1,13x). **Ama:** (1) **2 dk gecikmede kayboluyor** (1,03x, en iyi hariç 0,99x;
  komşu eşiklerin hiçbiri 6 günün 5'inde > 1 değil); (2) 1 dk'da bile komşu eşiklerin sadece %35'i en iyi işlem hariç
  > 1, %24'ü en iyi 3 hariç → kazanç az sayıda büyük işleme ve dar bir eşik bölgesine (piyasa değeri ≥ $300 bin, 5 dk
  hacim ≥ $100 bin) dayanıyor; (3) 6 gün, ~100 işlem. → **aday, kanıt değil**: ancak ≤ 1 dk'da uygulanırsa ve yeni
  günlerde tutarsa. Canlı uygulama için tüm-pazar verisi gerçek zamanlı gerekir (mezuniyetten sonraki 3 saatteki
  ~70 coin; pump.fun API'si dakikada ~20 istek → coin başına websocket ya da benzeri).
- **İleri test ilk gün (9 Ekim, `research/pump_forward.csv`):** 548 mezuniyet, 20 işlem, $100'da 1,00x (ortanca 0,85x,
  en iyi hariç 0,96x; 2 dk gecikmede 0,89x). Kullanıcı (10 Ekim): "kâr etmeyeni kâr ettirmeye çalışmanın anlamı yok,
  geçeriz; neden sadece mezuniyet?" → ileri test otomatik sürer, ~1 haftada kâr yoksa kapatılır.
- **Yeni coinler, tüm-pazar verisiyle (10 Ekim):** 3-9 Ekim'de curve'deyken 3. Fomo alıcısına ulaşan 10.452 coinden
  karışık sırayla indirilen tarafsız %26'sı (2.742 coin; mumu 3. alıcıya uzanmayan 88'i GeckoTerminal'in curve +
  PumpSwap havuzlarından tamamlandı), o andan 3 saat her dakika, 1 dk gecikme, curve maliyeti (`curve_net`: ücret %1,25,
  derinlik = curve'ün sanal SOL'u; taze curve'de $100 gidiş-dönüş **~%10**). 4 aile (3. alıcıda al, momentum, genç +
  hacim, dip), 51.600 kural, seçim 3-7 / sınav 8-9 Ekim: rastgele an 0,91x; eğitimde > 1 olanların sınavda > 1 payı
  **%5** (eğitimde ≤ 1 olanlarda %11) → kalıcılık yok; en iyi momentum eğitim 1,07x → sınav 0,78x. Tek ipucu "dip"
  (giriş sonrası zirveden %70+ düşmüş, piyasa değeri ≥ $20 bin, işlem sürüyor; 30-60 dk'da 1,3-2x'te sat): eğitim
  1,02-1,10x, sınav 1,06-1,16x ama sınavda 27 işlem ve 51.600 içinden 8 kural → şans düzeyinde; indirme tamamlanınca
  (kalan %74) aynı kuralla tekrar bakılır, değilse bırakılır. **Sonuç: yeni pump.fun coinlerinde insan hızında kâr yok.**
- **Kullanıcı (10 Ekim): Türkiye'den Robinhood erişimi yasak → sadece Fomo'da yayınlanan coinlerde işlem yapılabilir.**
  "Fomo'nun dokunmadığı coinlere de gir" fikri düştü; tüm-pazar verisi ancak Fomo coinleri için daha iyi sinyal olarak
  kullanılabilir (aynı coinler, daha zengin bilgi).
- **Fomo'nun pazar payı (9 Ekim akşamı, canlı örnek):** Robinhood ~20 dk'da V4 swap işlemlerinin **%10,5**'i Fomo
  (Fomo'nun dokunduğu havuzlarda **%21**); BNB ~40 dk'da flap.sh portal işlemlerinin **%5-8**'i; pump.fun örnek
  coinlerde hacmin %3-6'sı. → BNB de pump.fun'a benziyor; Robinhood'da Fomo akışı pazarı daha çok belirliyor.
- **Kullanıcıya sunulan seçenekler (9 Ekim akşamı):** (a) kasa Robinhood'a; inanç her hafta görülmemiş günlerle final
  sınavı (Perşembe Routine'i) + küçük tutarla `/canli` ile gerçek uygulama ölçümü; B4 (riskli seçimlerde 15 dk) Robinhood
  kârını artırır · (b) pump.fun'daki saniyelik avantaj ancak otomatik işlemle alınabilir — "bot alım-satım yapmaz"
  kararının değişmesi demek, kanıtı da yok (saniyelik işlem verisiyle ayrıca ölçülmeli) · (c) pump.fun verisi birikir,
  ileride tekrar.

### 4.4b Çıkış kuralları taraması ve satış fiyatı varsayımı (4 Ekim, kullanıcı: "farklı parametrelerle kârlılığı yukarı taşı")
`scripts/exit_study.py`: araştırmanın walk-forward seçimleri (5. alıcı, 10-30 Eylül; 1 Ekim sonrası **final sınavı,
dokunulmadı**), kural ızgarası: hedef (1,5/2/3/5x) ve hedefte satılan pay, zarar-kes, zirveden iz, süre sınırı (1-24 sa),
seçim (%1/%2/%5), tutar; masraflı, 30 sn, her hafta $1.000.
- **Olağan değerlemeyle** (çıkışta son 5 fiyatın ortancası, 6 saat işlem yoksa yarı fiyat — §6 kural 5) süre sınırlı
  kurallar çok iyi görünüyor: en iyi %2, 5x hedefte yarısı, kalan 1 saatte satılır → haftada ~9,9x (şimdiki kurallar
  2,77x). Bölge geniş (1-6 saat, 3-5x hedef hep 7-10x).
- **Hata arandı → önemli bulgu:** simülasyon, sessizleşmiş coini **son Fomo fiyatından** satabileceğimizi varsayıyor.
  Kötümser değerlemeyle (çıkıştan önceki 15 / 30 / 60 dk'da Fomo işlemi yoksa değer 0) bütün süresiz/uzun kurallar,
  **şimdiki kurallar dahil**, haftada ~0,8-1,4x'e iniyor; 1 saat sınırlı kurallar 15 dk eşikte 1,1-2,0x, 30 dk'da
  1,6-2,7x (5x hedef en iyi; üç haftanın hepsi > 1). → Kâr tahmininin büyük kısmı **çıkış anındaki gerçek satış
  fiyatına** bağlı; ne olumlu ne kötümser değerleme doğru — gerçek değer arada.
- Sonuç: (1) kısa tutma (1 saat) + yüksek hedef (3-5x) her değerlemede şimdiki kurallardan iyi; (2) mutlak kâr ancak
  çıkış anında zincirde gerçekten satılabilecek tutar ölçülerek bilinir (eski bloklarda satış simülasyonu, dRPC +
  `V4SellProbe` / Pons curve). Kâğıt test de aynı varsayımı kullanıyor (`paper.last_value`), `/karne` iyimser olabilir.

### 4.4c Gerçek çıkış değeriyle kural taraması (4 Ekim, §0 A10)
`scripts/exit_truth.py`: en iyi %2'lik 222 seçimin (10 Eylül – 1 Ekim) çıkış anlarında (1/3/6/24 sa) zincirdeki gerçek
fiyat (Pons curve + coinin bütün V4 havuzlarındaki işlemler). Likidite çekilmesi için şu kural kullanıldı: havuzun net
likiditesi bir blok sonunda zirvesinin %20'sinin altına iner ve bu, Fomo'nun işlem yaptığı havuzda son işlemden sonra
olur. Sonuç: gerçek / son Fomo fiyatı ortancası 1,00, ama seçimlerin **~%20'sinde (45) likidite çekilmiş** →
değer 0. Ölçülemeyen %3-6 (coin başka havuza geçmiş); iki yönde de değerlendi (0 / Fomo fiyatı), sonucu değiştirmiyor.
`scripts/exit_truth_rules.py` (aynı simülasyon: masraflı, 30 sn, haftalık $1.000; 3 hafta, 10-30 Eylül):
- **Şimdiki kurallar** (2x'te yarı, %50 zarar-kes, zirveden %50) gerçek değerle haftada **0,80-1,17x** (süre sınırına
  göre) → kârsız. Olağan değerlemenin en iyisi (5x'te yarı, 1 sa) 9,9x değil **2,0x**.
- **En iyi: 5x'e ulaşınca hepsini sat** (zarar-kes yok, kalan 1-24 sa sonra satılır; süre neredeyse fark etmiyor):
  haftada **~3,15x** (2,85 / 6,27 / 1,76; en kötü hafta 1,76x; en iyi %1 hariç 3,0x). Komşu kurallar da aynı bölgede
  (en iyi 8'in hepsi "5x'te hepsi").
- **Tuzak eleme denemeleri kötüleştirdi:** sadece Pons coinleri → 1,30x (büyük kazananların yarısı Pons dışı);
  güven puanı ≥ 50 (her gün önceki günlerle eğitilen) → 2,25x. 5x'te hemen satınca rug'lar çoğunlukla sonra geliyor.
- **Hata arandı** (`scripts/exit_truth_delay.py`): 221 seçimin 79'u 3 saat içinde 5x'e ulaşmış, ortanca **9,6 dk**
  sonra. Zincirde ölçülebilen 50'sinin hepsinde zincirdeki fiyat da 5x civarı (ortanca 5,4x, en düşük 3,4x) → veri
  hatası değil. **Satış gecikmesi:** 1 dk geç → 3,55x, 5 dk → 6,1x (yükseliş sürüyor), **15 dk → 79'un 17'sinde
  likidite çekilmiş** (4,3x). → Kural ancak bildirim anında ve hızlı uygulanırsa işe yarar; "5x oldu" haberi anında
  gelmeli ve satış birkaç dakika içinde yapılmalı.
- Sınırlar: sadece 3 hafta; kural aynı haftalarda seçildi (ızgarada 120 kural); 1 Ekim+ final sınavı için yalnız 1
  seçim var → asıl sınav yeni günler ve kâğıt test olacak.
- **Final sınavı (7 Ekim):** sunucudaki model (`paper_model.json`, 1 Ekim 11:18'e kadar eğitildi) hiç görmediği
  1 Ekim 11:31 – 6 Ekim günlerinde, bot gibi seçim (son 48 saatin en iyi %2'si; `fresh_test.py --picks`): 1.220 coin
  5. alıcıya ulaştı, **26 seçim, 2x %71** (17/24; araştırma %64). Gerçek çıkış değeri (`exit_truth.py`): seçimlerin
  **%35'inde likidite çekilmiş** (araştırmada %20). Aynı simülasyonla (~5,5 gün, tek "hafta"):
  **5x'te hepsini sat → 1,60x** (1 / 3 / 24 sa sınırı 1,59-1,60x; en iyi işlem hariç 1,39x); şimdiki kurallar
  (süre sınırıyla) 0,87-0,98x; 5x'te yarı 1,07x; sadece Pons 1,29x. → 3 haftada seçilen kural görülmemiş günlerde de
  en iyisi ve kârlı; haftalık oran araştırmadan düşük (seçim az: pazar küçüldü, §0 A4). Güven puanı filtresi
  sınanamadı (güvenlik verisi 2 Ekim'de bitiyor).
- **Final sınavı, yeni günlerle (9 Ekim):** 1-8 Ekim (model hâlâ görmedi), 1.540 coin, **33 seçim, 2x %67** (20/30),
  1 sa 2x %52; likiditesi çekilmiş %33. Gerçek çıkış değeriyle 1-7 Ekim haftası (8 Ekim 3 günden kısa, hafta sayılmadı):
  **5x'te hepsi → 1,58x** (1/3/24 sa sınırı 1,55-1,58x); şimdiki kurallar **0,82-0,85x**; sadece Pons + şimdiki
  kurallar ~1,0x. → Sonuç 7 Ekim'deki sınavla aynı: 5x kuralı görülmemiş günlerde de kârlı, şimdiki kurallar zararda.

### 4.7 Kâğıt test değerlendirmesi ve kararlar (9 Ekim, §0 A4)
Karne (3-8 Ekim, ~5,5 gün; model 1 Ekim'e kadarki veriyle eğitildi): ana model 1.038 coin puanladı, **19 seçim**, 2x yapan
9, zarar-kes 9; şimdiki kural kasa **1,02x** (açık/kalan pay son Fomo fiyatıyla → iyimser), 5x kuralı **1,06x** (15
seçim, en eski 4'ünün işlem geçmişi silinmişti; 5x yapan 4, 3 saatte satılan 11, likiditesi çekilmiş 2). Holder modeli:
17 seçim, **1,14x** / 5x ile **1,13x** (5x yapan 5). Aynı dönemin final sınavı (bot gibi seçim, `exit_truth` gerçek çıkış,
22 seçim): 5x kuralı 1,20-1,27x, şimdiki kurallar 0,86-0,91x → karne sınavla tutarlı; şimdiki kural gerçekte zararda.
Seçim günde ~3,5 (pazar küçülüyor, §0 A4 eski notu: bot işlem kaçırmıyor). Hedef (haftada kasa 2x) tutmadı.
**Kullanıcı kararları:** 1 satış kuralı 5x (B1) · 2 `/canli` açılmıyor ("henüz istediğimiz seviyede değiliz") · 3 model:
"kârlı olan hangi modelse o" (B2) · 4 seçim payı %5 ölçülsün (B3) · 5 iyileştirme çalışmaları (B4) · 6 yeniden eğitim
(D8) · 7 pump.fun'da kâr hedefli model (A8).

**Seçim payı (9 Ekim, §0 B3):** `exit_truth.py` araştırmanın en iyi %5'ine (553 seçim) ve geçen haftanın modeliyle taze
1-8 Ekim'in en iyi %5'ine (86 seçim, bot gibi 48 saatlik eşik) genişletildi; `exit_truth_rules.py` %1/%2/%3/%5.
5x kuralı (3 sa, kasanın %4/%2/%1'i): araştırma %2 3,15x · %3 3,30x · %5 3,12x (en kötü hafta 1,75 / 1,78 / 2,34);
taze %2 1,29x · %3 1,47x · %5 1,72x. Dikkat: tazede "%2" burada %5'lik seçimlerin puanca üst %40'ı; bot gibi %2 eşiğiyle
aynı model 1,57x vermişti (33 seçim) → bu büyüklükte örneklerde fark gürültü düzeyinde, ama yön aynı: pay büyüdükçe
kasa en az aynı kalıyor, en kötü hafta iyileşiyor; en üstteki seçimlerde rug payı daha yüksek (%33 ↔ %16).

### 4.8 Riskli seçimler ve 5x kuralı (9 Ekim, §0 B4)
Araştırmanın en iyi %5'i (553 seçim, 10-30 Eylül; güvenlik verisi 18 Eylül'den, 303 seçimde): Pons coinlerinde rug **%0**
(372), Pons dışı %28; havuzunda hook olmayan 49 seçimde rug %65 (2x %69), launchpad dışı sahibi olan 36'da rug %83
(2x %81). Bu riskli seçimleri elemek (`exit_truth_rules.py` filtreler `sahipsiz` / `hookvar` / `ikisi`) 5x kuralında
kasayı düşürüyor: en iyi %5'te 3,12x → 1,65-1,77x/hafta (17-23 Eylül haftası 4,56x → ~0,9x); sadece Pons 1,19x.
`scripts/risky_picks.py`: riskli 50 seçimin 26'sı 3 saatte 5x yapıyor (ortanca 9 dk; normal 253'ün 47'si, 14 dk),
45'inde likidite çekiliyor (ortanca 17 dk). İşlem başı (5x ya da süre dolunca): riskli **~2,6-2,7x** (5 dk – 3 sa
arası neredeyse aynı; erken çıkış sıfırları 13 → 6'ya indirir ama 5x'leri de keser), normal ~1,2-1,3x (kısa süre
ortancayı yükseltir, ortalama aynı). 5x yapan 26 riskli coinin hepsinin likiditesi sonra çekiliyor; 5x anından
çekilmeye 0,5 – 59 dk (ortanca ~14 dk; 1 dk içinde 3, 5 dk içinde 5). → Kâr büyük ölçüde "pompala-çek" coinlerden
geliyor; 5x'te **hemen** satılırsa yakalanıyor. Sınır: 2 hafta, 50 riskli seçim.
**Ekim doğrulaması (9 Ekim, kullanıcı "evet"):** 1-8 Ekim'in en iyi %5'i (86 seçim, geçen haftanın modeli; sahiplik
`security_study.py`, hook seçimlerin havuz Initialize olaylarından): riskli 35 (%41). 5x kuralı (3 sa) kasa: hepsi
**1,72x**, riskliler elenince 1,04-1,27x, sadece Pons 1,10x → **elemek yine zararlı**. İşlem başı: riskli 5x ya da
3 sa 1,45x, **5x ya da 10-15 dk 1,76-1,78x**; normal 1,27-1,41x (süreye pek bağlı değil). Riskli 11'i 5x yaptı; 5x →
çekilme 4,5-44 dk (2 dk içinde hiç), 4'ü hiç çekilmedi. Eylül'de de riskli seçimlerde 15 dk (2,69x) ≥ 3 sa (2,60x).
→ İki ayda tutarlı: riskli seçimleri **tutmak**, ama 5x gelmezse **15 dk'da çıkmak**; normal seçimlerde 3 sa kalabilir.

### 4.9 Tüm-pazar kriterleri, ön sonuç (11 Ekim gece, §0 B5)

Araştırma DB 3 Eylül – 11 Ekim (oturum ortamı 7 GB RAM: `winner_study.py` takas alanı olmadan çöküyor → 12 GB swap).
5. alıcı anı 22.609 coin (15.283 Pons, 7.326 V4). `rh_market.py download ... 5 8`: ilk saat ~200 coin/dk, sonra ~27/dk
(kalan: yoğun günlerin Pons coinleri 30 Eyl – 2 Eki, 6-7 Eki + bütün V4 coinleri; tahmin 6-7 saat). 11.255 Pons coinle
**ön karşılaştırma**: sadece Pons coinleri, kapsaması ≥%95 olan 24 gün (10-28 Eyl, 3-4 ve 9-11 Eki; 8.908 an) — evren
bot'unkinden dar (V4 ve yoğun günler yok), sonuç yön gösterir.

Tek tek: 2x olanlar ↔ olmayanlar farkı küçük (son 5 dk işlem/alım biraz yüksek: 127 ↔ 107, 83 ↔ 68; Fomo payı ikisinde
de %2,8). Walk-forward (`market_study.py`, ilk test günü 14 Eyl, 18 gün):

| Seçim | 20 kriter | + tüm pazar |
|---|---|---|
| en iyi %5 | 2x %46,9 (±7), en kötü gün %28 | 2x %55,1 (±6), en kötü gün **%0** |
| en iyi %2 | %49,1 (±10), en kötü %25 | %55,4 (±11), en kötü %0 |
| en iyi %1 | %63,8 (±14) | %55,0 (±15) |

17 Eyl'den (15 gün) %5'te 48,0 ↔ 52,1; 26 Eyl'den (6 gün) 56,5 ↔ 55,0. → Botun çalıştığı %5'te +4-8 puan ama
güven aralığı içinde, gün gün kararsız (sıfırlı günler), %1'de kötüleşiyor. **Belirgin iyileşme yok**; kâr ölçümü
(`exit_truth.py`) yapılmadı. **Kullanıcı kararı (12 Ekim): B5 kapatıldı** ("buradan sonuç çıkmayacak, kârlı olana
odaklanalım"); indirme yarım bırakıldı.

### 4.10 5x'ten sonra ne yapmalı (12 Ekim, §0 B6)

`scripts/after5x.py`: araştırmanın gün gün yeniden eğitilen en iyi %5'i (`profit_study.py`, 5. alıcı; 10 Eylül – 11 Ekim,
668 seçim, 3 saatte 5x yapan 153). 5x Fomo'da görülür (bot gibi iki ardışık alım); sonrası zincirdeki gerçek fiyatla
(5x anında Fomo'nun işlem yaptığı curve/havuz, likidite çekilince 0). Kurallar yalnız 5x yapanlarda farklılaşır
(5x yapmayan 3 saatte satılır); "fark" = kuralın bütün seçimlerde işlem başına getirdiği (5x'te hemen hepsini satmaya göre).

| 5x'ten sonra | Eylül (127 5x): 5x'lerde ort · medyan · sıfır · fark | Ekim (26 5x) |
|---|---|---|
| hemen hepsini sat (bot) | 4,32x · 4,57 · 0 · — | 4,40x · 4,42 · 0 · — |
| yarısı hemen, kalan 10 dk sonra | 5,69x · 4,45 · 0 · **+0,31** | 4,73x · 4,85 · 0 · +0,08 |
| 5 dk sonra hepsi | 5,81x · 4,96 · 8 · +0,34 | 4,65x · 4,93 · 0 · +0,06 |
| 10 dk sonra hepsi | 7,05x · 4,38 · 13 · **+0,62** | 5,07x · 4,44 · 1 · **+0,16** |
| 15 / 20 / 30 dk sonra | +0,42 / +0,29 / −0,13 (sıfır 26 / 35 / 46) | +0,11 / +0,04 / −0,53 |
| zirveden %20-50 düşünce sat (iz) | −0,25 – −0,33 | −0,12 – −0,50 |

- 5x'ten sonra yükseliş birkaç dakika sürüyor, ~15 dk'dan sonra likidite çekilmeleri (sıfırlar) baskın geliyor; 10 dk
  tepe, komşuları (5-15 dk) de artıda. 30-60 sn satış gecikmesi sonucu pek değiştirmiyor.
- **İz kuralı kötü:** rug'lar fiyat düşüşüyle değil tek işlemde likidite çekilmesiyle geliyor; iz o ana kadar satmıyor.
- **Kazanç birkaç büyük coinden:** 10 dk kuralı 5x'lerin ancak yarısında daha iyi. Eylül'de en iyi 5 hariç de artıda
  (+1,3x/5x), **Ekim'de en iyi 3 hariç ~0, en iyi 5 hariç eksi** (26 5x, küçük örnek). "Yarısı hemen, kalan 10 dk" daha
  az oynak (sıfır yok; Ekim'de en iyi 5 hariç −0,16).
- Sınır: riskli seçim ayrımı (hook / sahip, B4) bu çalışmada yok; havuz derinliği/satış etkisi hesaba katılmadı (küçük tutar).

### 4.11 Hız ve seçim payı (12 Ekim, §0 B6 2./3. yön)

**Hız (2. yön):** 150 5x seçiminde zincirdeki fiyatın (curve/havuz) 5x'e ilk çıktığı an ile Fomo'nun 5x'i (iki ardışık
alım, botun gördüğü) arasındaki fark ortanca **~1 sn** (çeyrekler 0-14 sn); zincir 26'sında ≥30 sn önce davranmış ama o anda
satmak 5x fiyatından ancak %5 iyi. → Fomo işlemlerinden 5x'i izlemek yeterli, zinciri ayrıca izlemek kazandırmıyor.
Botun kendi gecikmesi `/karne`'deki "seçim gecikmesi". 30-60 sn kullanıcı gecikmesi de sonucu pek değiştirmiyor (§4.10).

**Seçim payı (3. yön, yarım):** `profit_study.py` artık en iyi %10'u da yazıyor. Eski kuralla (iz, masraflı) %10 haftalık
kasada %5'ten kötü (%5-10 dilimi işlem başı ~eksi). 5x kuralı için ön bakış (sadece Fomo verisi): 3 saatte 5x oranı
%5-10 diliminde Eylül %16 (%2-5: %14, en iyi %2: %36), Ekim %12 (%25, %20). Kesin ölçüm `scripts/share5x.py` (5x yapmayanların
3 saatteki zincir değeri) — indirme yarıda bırakıldı (kullanıcı, 12 Ekim: "bi duralım"); `veri` dalında
`arastirma/2026-10-12/events_3h.jsonl.gz` (~290/956 coin), `--fetch` kaldığı yerden sürer (~25 dk).

### 4.12 Haftalık final sınavı ve yeniden eğitim (15 Ekim, §0 D8 / B2)

Sunucudaki modeller (7 Ekim 23:55'e kadar eğitildi) görmedikleri **8 Ekim – 15 Ekim 05:40**'ta, bot gibi seçim
(`fresh_test.py --model … --top 0.05 --picks`, 48 saatlik %5 eşiği): 1.007 coin 5. alıcıya ulaştı (günde ~130-150;
hepsinin 2x oranı %34). Gerçek çıkış `exit_truth.py`; risk bayrakları seçimlerin `owner()`'ı + havuz hook'u
(`pick_flags.py`); botun kuralı (5x'te hepsini sat, yoksa 3 sa; riskli seçimde 15 dk) kasa simülasyonuyla
(`exit_study.weeks`: $1000, %4/%2/%1, masraflı; lo = ölçülemeyen oran 0, hi = Fomo fiyatı). 8-14 Ekim tek hafta.

| | ana model | holder modeli |
|---|---|---|
| seçim (2x süresiz · 1 sa'te 2x) | 57 (%55 · %40) | 58 (%57 · %38) |
| 3 saatte 5x · riskli · Pons · 3 sa'te likidite çekilmiş | 11 · 33 · 28 · 7 | 13 · 32 · 25 · 8 |
| **botun kuralı** (riskli 15 dk) kasa/hafta lo – hi | **1,92 – 1,96x** | **2,04 – 2,07x** |
| en iyi işlem hariç | 1,64 – 1,67x | 1,74 – 1,77x |
| 5x ya da 3 sa (herkes) | 1,99 – 2,09x | 1,95 – 2,02x |
| işlem başı ort (botun kuralı): riskli · normal | 1,81x · 0,90x | 1,77x · 1,26x |
| `exit_truth_rules` 5x/1 sa, pay %2 · %3 · %5 (lo) | 1,78 · 2,06 · 2,08 | 1,65 · 1,85 · 1,87 |

- İki model de geçen haftadan iyi (1-7 Ekim: ana 1,57x, holder 1,25x) ve hedefe (haftada 2x) yakın; seçimlerin %40'ı
  1 saatte 2x. Kâr yine riskli seçimlerden; 15 dk kuralı bu hafta ana modelde −0,07, holder'da +0,09 (birkaç coin).
- **Ana ↔ holder:** botun kuralıyla holder +0,12 (en iyi işlem hariç +0,10) — tek haftada ~1 işlemlik fark; 5x/3 sa'te
  ana önde. İki hafta birlikte ana 1,57 × 1,92 ≈ 3,0 ↔ holder 1,25 × 2,04 ≈ 2,6 → **öneri: gerçek bildirim ana modelde
  kalsın**, holder kâğıt testte; fark birkaç hafta aynı yönde büyürse değiştirilir. (Kullanıcı kararı bekleniyor.)
- **Yeniden eğitim:** `retrain.py` adımları, veri 15 Ekim 06:00'a kadar (arşiv sonu 3 Ekim → 12 gün zincirden;
  bot günleri bunun içinde). Ana model 22.937 an (2x 7.474), 20 kriter, eşik 0,4980. **Disk:** oturumun disk payı
  (~30 GB) DB (14 GB) + 12 GB takas dosyasıyla doldu; transfer indirmesi 18-29 Eylül coinlerinde (5.006 an) durdu →
  holder modeli bu anlar olmadan eğitildi (17.931 an, 2x 5.907, eşik 0,5198; `paper_export.py --holder` artık transfer
  logu hiç indirilmemiş coinleri eğitimden çıkarır — §6 kural 10'daki "geç an" boşluğu değil). `retrain.py`: transfer
  indirmesi sadece 5. alıcı coinleri, yeniden eskiye (durursa son günler tam); SQLite geçici dosyaları `/dev/shm`'de.
  Sonraki oturumda takas dosyası en fazla 4 GB olsun (`winner_study` için yeter).
- Yeni modeller kâğıt teste kurulunca karne o andan sonrası için ayrı okunmalı (`/karne <saat>`).

### 4.13 Haftalık final sınavı ve yeniden eğitim (22 Ekim, §0 D8 / B2)

15 Ekim modelleri (14 Ekim 05:48'e kadar eğitildi) görmedikleri günlerde, aynı yöntem (§4.12; `fresh_test.py --model
… --top 0.05 --picks`, `exit_truth.py`, risk bayrakları `pick_flags.py` + seçimlerin şimdiki `owner()`'ı, kasa
`exit_study.weeks`: $1000, %4/%2/%1, masraflı; lo = ölçülemeyen 0, hi = Fomo fiyatı). Tablo 15 Ekim 05:40 – 21 Ekim 24:00
(geçen haftanın sınavıyla çakışmasın diye; tek hafta). 14-21 Ekim'de 1.104 coin 5. alıcıya ulaştı (günde ~105-170;
hepsinin 2x oranı %31).

| | ana model | holder modeli |
|---|---|---|
| seçim (2x süresiz · 1 sa'te 2x) | 55 (%55 · %29) | 43 (%50 · %30) |
| 3 saatte 5x · riskli · Pons | 11 · 28 · 18 | 10 · 21 · 15 |
| **botun kuralı** (riskli 15 dk) kasa/hafta lo – hi | **1,37 – 1,53x** | **1,32 – 1,45x** |
| en iyi işlem hariç | 1,22 – 1,37x | 1,18 – 1,29x |
| 5x ya da 3 sa (herkes) | 1,53 – 1,89x | 1,57 – 1,65x |
| yan kural: 5x'te yarısı, kalanı 10 dk (riskli 15 dk) | 1,86 – 2,07x | 2,08 – 2,26x |
| işlem başı ort (botun kuralı): riskli · normal | 1,40x · 1,07x | 1,34x · 1,30x |
| `exit_truth_rules` 5x/1 sa, pay %2 · %3 · %5 (lo) | 1,81 · 1,69 · 1,72 | 1,45 · 1,57 · 1,52 |

- Geçen haftadan (ana 1,92x, holder 2,04x) düşük; seçimlerin ancak %29-30'u 1 saatte 2x (geçen hafta %38-40). Hedef
  (haftada 2x) tutmadı. Haftalar (ana): 1,57 → 1,92 → 1,37.
- **Ana ↔ holder:** botun kuralıyla ana +0,05-0,08 (en iyi işlem hariç de); üç hafta birlikte ana ≈ 4,1 ↔ holder ≈ 3,4 →
  **öneri: gerçek bildirim ana modelde kalsın.**
- **15 dk kuralı (B4) bu hafta zararlı:** riskli seçimlerden 5x'ini 15 dk'dan sonra yapan 3-4 coin kaçtı (40-127. dk'da
  5x); kasa ana −0,16, holder −0,25 (geçen hafta −0,07 / +0,09). Ana modelde iki hafta üst üste eksi → birkaç hafta daha
  izlenip kullanıcıyla konuşulacak (riskli seçimde süre 15 dk ↔ 3 sa).
- **Yan kural (B6) önde:** 5x yapan seçimlerin bir kısmı 10 dk'da 7-14x'e çıktı; birkaç coine bağlı ama en iyi işlem
  hariç de önde. ~26 Ekim karşılaştırmasında `/karne` ile birlikte bakılacak.
- **Yeniden eğitim:** veri 21 Ekim 24:00'a kadar (arşiv 3 Ekim 08:14'te bitiyor, bot günleri 3 Ekim 15:03'ten → aradaki
  7 saat zincirden; `retrain.py` artık sadece bu boşluğu blok numarasıyla indirir — eskiden 2 haftayı indiriyordu). İki
  model 3 Eyl – 20 Eki 23:46, 23.936 an (2x 7.777); ana 20 kriter, eşik 0,4889; holder 28 kriter, eşik 0,4783 — bu kez 24.040
  coinin transfer logu tam indi (DB ~17 GB; takas dosyası kapatılınca disk yetti). `transfer_features.py` bütün coinlerde
  tek seferde çalışınca oturum makinesi (8 GB) yeniden başladı → coinler 4 parçada işlendi.

### 4.14 Fomo'nun yeni kontratları, haftalık final sınavı ve yeniden eğitim (29 Ekim, §0 B7 / D8 / B2)

**Fomo kontrat değişikliği (B7).** Gece arşivinde botun gördüğü işlemler 26 Ekim 14:00 UTC'de kesildi (25 Ekim 51.356, 26
Ekim 13.549 — 14:00'ten sonra ~40, 27 Ekim 32, 28 Ekim 58). Zincirde Fomo'nun olayı (`0xafbab204…`) sürüyor ama artık
`0x5567954c…` (kullanıcı → executor ayağı) ve `0x0729e2a4…` (executor → kullanıcı) yayınlıyor; işlemlerin bir kısmı ERC-4337
EntryPoint v0.7 üzerinden. Yeni çift 22 Ekim 17:44'ten (blok 95.294.115) beri küçük payla (%3-10), 26 Ekim ~14:00'ten beri
neredeyse tamamı (~%98). Ayaklar aynı (alım: ödeme → executor, executor → alıcıya token; satış: token → executor, executor
→ bir ödeme adresine USDG; DEX'in executor'a ödediği USDG olaydaki tutarla aynı). Farklar: token ödeyenden farklı (yeni)
bir cüzdana gidiyor; USD'siz alım payı %6 → %13-22 (ETH/WETH ile ödenen). BNB Chain'de de aynı adresler (`fombnb` aynı
şekilde kördü). Düzeltme kodda (iki çift okunuyor, test `test_second_contract_pair`); araştırma DB'sinde 22 Ekim 17:44'ten
sonrası zincirden yeniden indirildi (233 bin işlem; günler: 23 Ekim 40 bin · 24-25 Ekim 52 bin · 26 Ekim 23 bin · 27 Ekim 17 bin
· 28 Ekim 32 bin — pazar da küçülüyor).

**Final sınavı.** 22 Ekim modelleri (20 Ekim 23:46'ya kadar) görmedikleri **22 Ekim 00:00 – 28 Ekim 24:00**'te, §4.13'ün
yöntemiyle (gerçek çıkış `exit_truth.py`, risk bayrakları `pick_flags.py` + şimdiki `owner()`, kasa $1000, %4/%2/%1,
masraflı; lo = ölçülemeyen 0, hi = Fomo fiyatı). **Seçim eşiği değişti:** 432 coin 5. alıcıya ulaştı (günde ~40-85, önce
~150) → son 48 saatte 300'den az puan olduğu için bot `paper.PaperBook.bar` gereği modelin sabit başlangıç eşiğini kullanır
(%2 eşiği); `fresh_test.py`'nin 48 saatlik çizgisi (≥200 an) bu hafta hiç seçim vermediğinden seçimler botun kuralıyla ayrı
bir küçük betikle yapıldı (aynı puanlama).

| | ana model | holder modeli |
|---|---|---|
| seçim (2x süresiz · 1 sa'te 2x) | 11 (%80 · %55) | 18 (%73 · %39) |
| 3 saatte 5x · riskli · Pons | 1 · 11 · 2 | 2 · 16 · 6 |
| **botun kuralı** (riskli 15 dk) kasa/hafta lo – hi | **0,90 – 0,92x** | **0,88 – 0,89x** |
| en iyi işlem hariç | 0,88 – 0,90x | 0,84 – 0,86x |
| 5x ya da 3 sa (herkes) | 0,92 – 1,07x | 0,92 – 1,08x |
| yan kural: 5x'te yarısı, kalanı 10 dk | 0,90 – 0,92x (5x 15 dk içinde gelmedi) | 0,88 – 0,89x |
| `exit_truth_rules` 5x/1 sa, pay %2 · %3 · %5 (lo) | 0,92 · 0,88 · 0,92 | 0,91 · 0,96 · 0,92 |
| aynı, **2x'te hepsini sat**, 1 sa · 3 sa (pay %5, lo) | 1,07 · 1,07 | 1,06 · 1,07 |

- Seçimlerin 2x oranı yüksek (%73-80) ama 5x'e neredeyse hiçbiri ulaşmadı; ana modelin seçimlerinin %40'ında 3
  saatte likidite çekilmişti (holder %23'ü 24 saatte). Hedef tutmadı; haftalar (ana): 1,57 → 1,92 → 1,37 → 0,91. Bu hafta 2x'te satış 5x'ten iyi (tek hafta, 11-18
  işlem; B6'ya veri).
- **Ana ↔ holder:** botun kuralıyla ana +0,02-0,03; dört hafta ana ≈ 3,7 ↔ holder ≈ 3,0 → **öneri: ana modelde kal.**
- Bot 26 Ekim 14:00'ten sonra kördü: gerçek kâğıt testte bu günlerin seçimleri yok (sınav zincirden indirilmiş veriyle).

**Yeniden eğitim.** Veri 29 Ekim 06:13'e kadar (arşiv + bot günleri; 22 Ekim 17:44'ten sonrası zincirden, iki çiftle).
İki model 3 Eyl – 28 Eki 05:19, 24.418 an (2x 7.909; geçen hafta 23.936); ana 20 kriter, eşik 0,4228; holder 28 kriter,
eşik 0,4343 (24.487 coinin transfer logu tam). Pazar inceldiği için (48 saatte <300 puan) bot birkaç gün bu sabit eşikle
seçecek (son günlerin ~%5'i). Taze gün kontrolü bu hafta anlamsız (<1 gün). **Oturum notları:** `winner_study` 8 GB'ı
aştı (swap 4 GB + tepe ~6,6 GB RAM; takas 4 GB'tan az olmasın); disk için `veri` dalı çekildikten sonra paketi silindi
(`git worktree remove`, ref silme, `git gc --prune=now`: .git 6 GB → 3 MB; DB transferlerle ~19 GB); `transfer_features`
4 parçada. `veri` dalında `robinhood/2026-10-22 … 28` zincirdeki tam veriyle yeniden yazıldı (kısmi klon:
`git fetch --depth 1 --filter=blob:none`). **5 Kasım için:** 29 Ekim 00:00'dan düzeltmenin sunucuya kurulduğu ana kadar
bot verisi hâlâ eksik → `retrain.py`'den önce o aralığı `fomo_download.py` + `data_merge.py --fill` ile doldur.

### 4.15 Haftalık final sınavı ve yeniden eğitim (5 Kasım, §0 D8 / B2 / B6 / B7)

**Veri.** Bot hâlâ kör: `veri` dalındaki `robinhood/2026-10-29 … 11-04` günde 10-35 işlem → 29 Ekim düzeltmesi (B7) sunucuya
kurulmamış. Zincirde Fomo'nun yeni çifti işliyor (5 Kasım sabahı 10 dk'da eski çift 9, yeni 203 olay). Araştırma DB'si: parquet
arşiv + bot günleri 28 Ekim'e kadar, 3 Ekim'deki 7 saatlik boşluk ve 29 Ekim 00:00 – 5 Kasım 06:00 zincirden (`fomo_download.py`,
189 bin işlem; günde 14-44 bin — 31 Ekim, 2-3 Kasım ince). (Not: `data_merge.py --fill` ile `fomo_download`'ın 300 blokluk payı
çakışır → iki uçta kopya satır; 115 kopya silindi. Boşluk için `retrain.py`'nin yaptığı gibi düz birleştirme kullan.)

**Final sınavı.** 29 Ekim modelleri (28 Ekim 05:19'a kadar) görmedikleri **29 Ekim 00:00 – 4 Kasım 24:00**'te. Pazar ince
(günde ~26-75 coin 5. alıcıya, 48 saatte <300 puan) → bot modelin sabit başlangıç eşiğiyle seçer; `fresh_test.py` artık bunu
`--bot-bar` ile birebir yapar (`paper.PaperBook.bar`). Botun kuralı ve yan kurallar yeni `scripts/weekly_exam.py` ile (gerçek
çıkış değeri `exit_truth.py` olaylarından, risk bayrakları `pick_flags.py` + şimdiki `owner()` — bu hafta hiçbir seçimde owner()
yok, risk = havuzda hook yok; kasa `exit_study.weeks`: $1000, %4/%2/%1, masraflı; lo = ölçülemeyen 0, hi = Fomo fiyatı).

| | ana model | holder modeli |
|---|---|---|
| seçim (2x süresiz · 1 sa'te 2x)¹ | 60 (%45 · %22) | 52 (%46 · %27) |
| sınav haftası seçimi · riskli · Pons · 3 sa'te 5x · 15 dk'da 5x | 50 · 46 · 13 · 7 · 3 | 44 · 35 · 16 · 7 · 3 |
| **botun kuralı** (5x ya da 3 sa, riskli 15 dk) kasa/hafta lo – hi | **1,31 – 1,31x** | **1,47 – 1,47x** |
| en iyi işlem hariç | 1,15x | 1,29x |
| 5x ya da 3 sa (herkes) | 1,30 – 1,37x | 1,41 – 1,50x |
| yan kural: 5x'te yarısı, kalanı 10 dk (riskli 15 dk) | 1,54x (en iyi hariç 1,24) | 1,73x (1,39) |
| 2x'te hepsini sat, yoksa 3 sa | 0,87 – 0,91x | 0,98 – 1,02x |
| işlem başı ort (botun kuralı, lo): riskli · normal | 1,24x · 0,44x | 1,41x · 0,74x |
| `exit_truth_rules` 5x/1 sa, pay %2 · %3 · %5 (lo)² | 1,30 · 1,43 · 1,36 | 1,49 · 1,56 · 1,49 |

¹ 28 Ekim 08:08 – 5 Kasım dahil (`fresh_test`). ² seçimler içindeki sıraya göre pay; `exit_truth_rules.py`'ye son keşif günü
olarak sınavdan sonraki bir gün verilmeli (yoksa bütün seçimler "final" sayılıp tablo boş kalır).

- Geçen haftadan (0,91x) iyi, hedefin (2x) altında; haftalar (ana): 1,57 → 1,92 → 1,37 → 0,91 → 1,31. Kâr yine riskli
  seçimlerden (hook'suz havuz); normal seçimler zararda (az sayıda).
- **Ana ↔ holder:** bu hafta holder +0,16 (en iyi işlem hariç +0,14). Beş hafta ana ≈ 4,9 ↔ holder ≈ 4,4; son üç hafta holder
  1,72 ↔ ana 1,63 → **öneri: ana kalsın**, holder gelecek hafta da önde biterse holder'a geçilsin (karar 3: "kârlı olan").
- **Yan kural (B6):** üç sınavın ikisinde belirgin önde (15-22 Ekim, bu hafta), birinde eşit (22-28 Ekim, 5x yok) → `/canli`
  satış takibini "5x'te yarısı, kalanı 10 dk sonra" yapmak önerildi. **15 dk kuralı (B4)** bu hafta nötr (bot ≈ 5x/3 sa).

**Yeniden eğitim.** Veri 5 Kasım 06:00'a kadar; iki model 3 Eyl – 4 Kas 05:54, 24.801 an (2x 8.006); ana 20 kriter, eşik
0,4744; holder 28 kriter, eşik 0,4835 (24.863 coinin transfer logu tam; `transfer_features` 4 parçada ~4 dk). Taze gün
kontrolü <1 gün, anlamsız. **Oturum notları:** `winner_study` tepe ~6,6 GB RAM + ~4 GB takas (takas 8-10 GB güvenli; işten
sonra kapat); transfer indirmesi ~75 dk, DB ~16 GB; disk için `veri` dalı seyrek + kısmi klonla çekildi (`--filter=blob:none`,
`git sparse-checkout` ile sadece `*.parquet` ve `robinhood/` — solana/bnb hiç inmez, 1,3 GB, ~1 dk).

### 4.16 Standart sınav: şimdiki yöntemin karnesi (10 Kasım, kullanıcının test ölçütü)

`scripts/scorecard.py`: kasa $1.000/hafta, işlem $100, alış 10 sn sonra, Fomo komisyonu + havuz etkisi (sabit çarpımlı
havuz; derinlik = bildirim öncesi Fomo işlemlerinden tahmin), hedef +$500/hafta. Seçimler: her gün önceki günlerle
eğitilen 2x modelinin en iyi %5'i (`profit_study.py`, 5. alıcı; son 2 günün puanlarına göre — bot ince pazarda sabit
eşikle biraz daha çok seçer). Çıkış zincirdeki gerçek değerle. Veri 10 Kasım 15:03'e kadar (12 Ekim'den sonrası zincirden).

| Hafta | Seçim | 5x'te hepsi: net kâr (en iyi işlem hariç) | 5x'te yarısı + 10 dk | Kötümser¹ |
|---|---|---|---|---|
| 10-16 Eyl | 248 | +$5.507 (+5.016) | +$11.725 | +$1.976 |
| 17-23 Eyl | 176 | +$5.484 (+5.078) | +$16.793 | +$2.652 |
| 24-30 Eyl | 130 | +$4.319 (+3.933) | +$6.767 | +$1.599 |
| 1-7 Eki | 88 | +$3.892 (+3.492) | +$4.652 | +$2.568 |
| 8-14 Eki | 50 | +$1.983 (+1.546) | +$3.077 | +$1.273 |
| 15-21 Eki | 59 | +$1.804 (+1.401) | +$2.581 | +$741 |
| 22-28 Eki | 25 | **+$33 (−314)** | −$38 | −$260 |
| 29 Eki – 4 Kas | 21 | +$1.211 (+845) | +$1.835 | +$854 |
| 5-10 Kas (yarım) | 5 | −$422 | −$422 | −$423 |

¹ 5x'te hepsi, havuz derinliği tahminin yarısı, alış 30 sn sonra. 60 sn gecikmeyle de aynı 7 hafta geçiyor (+$845 – 2.929).
- **8 tam haftanın 7'si hedefi geçti**; kalan hafta (22-28 Ekim) sıfır civarı. Eylül haftaları kural seçiminde
  kullanılmıştı (model görmedi, kural gördü); temiz haftalar 1 Ekim'den sonrası: 5'in 4'ü geçti.
- **Kâr pazarla birlikte küçülüyor:** haftalık seçim 248 → 21, kâr $5.500 → ~$1.200; son yarım haftada 5 seçim, hepsi zarar.
  İşlem başı ortalama kazanç düşmüyor (~+$20-60), fırsat sayısı düşüyor.
- Pons dışı seçimler kazancın kaynağı (işlem başı ort +$63, 5x %28 ↔ Pons +$7, %19); sadece Pons dışı işlem yapmak benzer
  kârı ~%40 işlemle veriyor (7 haftanın 6'sı geçti).
- $500 kasa + $100 işlem: ilk 5-7 işlem kaybedince kasa bitiyor (5 haftanın 3'ünde) → kullanıcı kasayı $1.000 yaptı.
- ~~**Zayıf nokta:** havuz derinliği tahmini kaba~~ → **ölçüldü (§4.16b):** gerçek derinlik tahminin ~3,75 katı, çıkışta
  havuz ücreti de düşülüyor; sonuç yine 7/8. Denetimdeki "işlem başı $100-250 tavan" iddiası eski doğrusal etki formülüne dayanıyordu (fazla sert).

### 4.16b Karne zincirden ölçülen havuz derinliği ve havuz ücretiyle (11 Kasım, devir iş 1)

**Ana bulgu eğilim:** ölçümle de 8 tam haftanın 7'si geçiyor, ama haftalık kâr düzenli düşüyor ve son üç dönem sıfır
civarı ya da zararda. Başlık varyantı (ölçülen derinlik + havuz ücreti/vergisi, 5x'te hepsini sat), haftalık net:
**+8.001, +5.980, +3.990, +4.250, +2.507, +2.209, +87 (22 Eki, kaldı), +1.120, −424 (5-7 Kas, yarım hafta, 5 seçim)**.
Her hafta modelin görmediği günler (her gün önceki günlerle eğitilen model, `profit_study.py`, walk-forward); Eylül
haftaları kural seçiminde kullanılmıştı (§4.16).

| Hafta | 5. alıcıya ulaşan coin | Seçim | 5x % | İşlem başı net (Pons dışı / Pons) | Eski | **Başlık** (en iyi hariç) | Yarısı+10 dk | Kötümser eski | **Kötümser başlık** |
|---|---|---|---|---|---|---|---|---|---|
| 10 Eyl | 6.074 | 248 | 23 | +32 (+45 / +27) | +5.507 | **+8.001** (+7.522) | +13.706 | +1.976 | **+5.023** |
| 17 Eyl | 3.594 | 176 | 23 | +34 (+93 / +3) | +5.484 | **+5.980** (+5.538) | +16.600 | +2.652 | **+4.129** |
| 24 Eyl | 2.574 | 130 | 22 | +31 (+37 / +27) | +4.319 | **+3.990** (+3.577) | +6.597 | +1.599 | **+1.799** |
| 1 Eki | 1.646 | 88 | 24 | +48 (+64 / +36) | +3.951 | **+4.250** (+3.862) | +4.888 | +2.650 | **+3.489** |
| 8 Eki | 1.020 | 50 | 20 | +50 (+106 / −28) | +2.078 | **+2.507** (+2.085) | +3.557 | +1.367 | **+2.015** |
| 15 Eki | 1.012 | 59 | 22 | +37 (+61 / −9) | +1.802 | **+2.209** (+1.744) | +2.939 | +741 | **+1.515** |
| 22 Eki | 459 | 25 | 12 | +4 (0 / +12) | +33 | **+87** (−269) | +9 | −259 | **−83** |
| 29 Eki | 402 | 21 | 29 | +53 (+81 / −64) | +1.185 | **+1.120** (+769) | +1.718 | +833 | **+793** |
| 5 Kas (yarım) | 250² | 5 | 0 | −85 | −422 | **−424** | −424 | −423 | **−426** |

Kötümser: derinlik ×0,5, alış 30 sn sonra. Tam haftalar: her varyantta 7/8 (normal, kötümser, yan kural). İşlem başı
net sınırsız kasayla, başlık varyantı. ² Seçim dosyası 7 Kasım'da bitiyor, coin sayısı 10 Kasım'a kadar.
- **Neden düşüyor:** 5. alıcıya ulaşan coin sayısı 15 kat azaldı (6.074 → 402), seçim de aynı oranda (pay hep ~%5);
  işlem başı net ve 5x oranı 29 Ekim'e kadar belirgin düşmüyor (+31…+53, %20-29), tek istisna 22 Ekim (%12). Yani
  görünen etki pazarın küçülmesi; **kenarın aşınıp aşınmadığı belirlenemedi** (son haftalarda 21-25 seçim, 5 Kasım'da 5:
  işlem başı ölçüm çok gürültülü).
- **Derinlik (`pool_depth.py`):** ölçülen derinlik tahminin medyan **3,75 katı** (çeyrek 1,4-10,1): V4 $14.600 ↔ tahmin
  $4.200, Pons curve $10.000 ↔ $2.500. Curve sabit çarpım: olaydaki eth'ten ücret+vergi düşülünce (satışta eklenince)
  `fit_spread` medyan 0,00003, %95'i < 0,002; her coinde sanal rezerv y0 = 1,68 ETH (ölçüm artefaktı değil). Curve
  derinliği k/y (sanal + gerçek rezerv). 0,005'ten kötü uyan 5 coin tahmine düşüyor. Kapsam (802 seçim): alış 745,
  5x 178/178, +10 dk 179, 3 sa çıkışı 577/579; hiç ölçülemeyen 46 seçim tahminle. Mekan alış → 5x arasında 64/175
  seçimde değişiyor (58'i curve → V4 mezuniyet), alış → çıkış 107/572 (76 curve ↔ V4); her an kendi bloğundaki son
  işlemin mekanıyla ölçülüyor.
- **Havuz ücreti/vergisi (`scorecard.py --fees`):** Fomo fiyatı (USDG ÷ token) mekanın ücret+vergisini içeriyor, Fomo'nun
  %0,5'ini içermiyor (o ayrı düşülüyordu, çift sayım yok). Eski karne çıkışı Fomo'nun **alış** fiyatından değerliyordu →
  satış ücreti hiç düşülmüyordu. Şimdi her Fomo fiyatı kendi yönüne göre havuzun marjinal fiyatına çevrilip (alış ÷ (1+b),
  satış ÷ (1−s)) satış ücreti bir kez düşülüyor. Curve: %1 ücret + coinin vergisi (coin başına sabit ayar: sadece %1,8'i
  zamanla değişiyor; o anki son 20 alış/satışın medyanı). Doğrulama: aynı coinlerde ardışık Fomo alış/satış fiyat oranı
  vergi dilimine göre beklenenle örtüşüyor (%1: 1,020 ↔ 1,020; %2: 1,041 ↔ 1,041; %3: 1,063 ↔ 1,063; fark medyanı
  0,0007). V4: Initialize'daki lpFee çoğu havuzda 0 (ücreti hook alıyor; hook vergisi okunmuyor) → ardışık Fomo
  alış/satış oranı V4'te 1,0296 → taraf başı **%1,48 taban, lpFee ile büyüğü alınıyor (toplanmıyor)**. Bu oran ardışık
  işlemler arasındaki fiyat hareketini de içerdiği için üst yanlı bir tahmin, ölçüm değil. Ölçülemeyen 45 seçimde %2.
- **Ayrıştırma (işlem başı, eski → başlık; Pons dışı / Pons):** derinlik +$3 / +$12,6; ücret (V4 tabanıyla) −$5 / −$3.
  Ücret tek başına (sadece lpFee): Pons dışı +62,7 → +58,4, Pons +7,5 → +6,2.
- **Pons kötümser koşulda işaret değiştiriyor** (eski −$8,2 → başlık +$6,2; sadece derinlik +$8,9). Sağlamlık: bayraklı 5
  coin ve yedek seçimler hariç +$7,1; kazancın %87 işlemde (medyan +$3), ama en çok kazandıran 10 işlem farkın %33'ü ve
  onlar hariç başlık **+$0,6** → Pons kötümser koşulda kabaca başa baş, net pozitif sayılmamalı. Mekana göre (kötümser):
  alış curve → çıkış V4 (mezun olan, 134 işlem) +$91; alış ve çıkış curve (144) −$49; V4 → V4 (197) −$9.
- Komutlar: `pool_depth.py fomo.db picks_top5.parquet pool_depth.parquet` (~15 dk + önbellek) →
  `scorecard.py fomo.db picks_top5.parquet events_top5.jsonl.gz --depth pool_depth.parquet --fees pool_depth.parquet
  --v4-fee-floor 0.0148` (kötümser: `--depth-scale 0.5 --delay 30`; `--dump` seçim başı sonuç yazar). `pool_depth.parquet`
  `veri` dalında `arastirma/2026-11-11/`.

### 4.16c Haftalık sınav (11 Kasım, devir iş 3)

Her Perşembe görev `PUSH=1 bash scripts/weekly_exam.sh` çalıştırır (~1 saat; zincir RPC'si gerekir): `veri` dalından fomo.db
(parquet arşivi + `robinhood/` günleri) → son 14 günün günlük işlem sayısı (birden düşüş = bot kör) → `winner_study` (3 Eylül'den)
→ `profit_study` (10 Eylül'den walk-forward, 5. alıcı, 2x modeli, en iyi %5) → `scorecard --fetch` → `pool_depth --reuse` →
karne (başlık varyantı: ölçülen derinlik + havuz ücreti, V4 taban %1,48; kötümser: derinlik ×0,5, 30 sn). Kalıcı dosyalar
`veri` dalında `arastirma/haftalik/` (seçimler, zincir olayları, derinlik; her hafta üzerine yazılır) + `karne_<gün>.txt`.
Hafta sınırları ilk seçimden (10 Eylül, Perşembe) 7'şer gün. Model her gün kendinden önceki günlerle eğitildiği için
(random_state=0) geçmiş haftaların seçimleri aynı veriyle değişmez; yeni hafta tabloya eklenir.

**İlk çalıştırma (11 Kasım, veri 10 Kasım sonuna kadar):** 811 seçim (10 Kasım'daki dosya 802; ortak 674 — o oturumun
fomo.db'si farklı kurulmuştu), derinlik 762 seçimde zincirden. Başlık varyantı haftalık net: +8.302, +5.867, +3.614, +3.901,
+2.961, +1.807, **+279 (22 Eki, kaldı)**, +796, 5 Kas yarım hafta (5 gün, 10 seçim) **−172** → tam haftalar **7/8**
(yan kural ve kötümser de 7/8). §4.16b ile aynı tablo: kâr pazarla düşüyor, 29 Ekim haftası hedefi zor geçiyor (+796;
kötümser +549, en iyi işlem hariç +445). İşlem başı: Pons dışı +$58,6 (5x %28), Pons +$16,7 (%18).

11 Kasım'dan itibaren (kullanıcı kararı) tabloya **ana yöntem** yazılır: sadece Pons dışı + yan kural (§4.16d); eski yöntem
(hepsi, 5x'te sat) yanında. Aşağıdaki ilk tablo eski yöntemle; yeni haftalar ikinci tabloya.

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

**Tablo 17 Aralık'ta düzeltilmiş ölçümle yeniden hesaplandı (§4.16e; aynı seçimler).** 17 Aralık sabah çalıştırması (düzeltmeden önce; 862 seçim, Pons dışı 367; veri 16 Aralık sonuna kadar, 10 Ara haftası tam):**
10 Ara haftası 11 Pons dışı seçim (toplam 12), −$353 → kaldı (en iyi hariç −440, kötümser −413, kârlı işlem %18, 5x yapan
yok; eski yöntem −448). Eğilim: ana yöntem **son 4 hafta 0/4** (+76, +439, −467, −353), üst üste ikinci zararlı hafta; son 3 haftanın 31 Pons dışı seçiminde hiç 5x yok; tam
haftalarda **ana 7/14 ↔ eski 10/14**. Geçmiş haftalar yine kaydı (toplam seçim 851 → 862; 26 Kas +295 → +439, 3 Ara −404 → −467,
eski yöntemde 22 Eki +177 → −493). Veri sağlığı: düşük gün yok (son 14 gün günde ~9-21 bin, 16 Aralık 9.826).

10 Aralık notu: 851 seçim, Pons dışı 349; 3 Ara haftası 7 seçim −$404 (en iyi hariç −430, kötümser −427, eski −407); son 4
hafta 0/4 (+121, +76, +295, −404); ana 7/13 ↔ eski 10/13; 26 Kas +471 → +295, 19 Kas +163 → +76, 12 Kas +197 → +121 kaymıştı.

3 Aralık notu: 862 seçim, Pons dışı 351; 26 Kas haftası 12 seçim +$471 (en iyi hariç +334, kötümser +449, eski +2.128);
son 4 hafta 0/4 (−401, +197, +163, +471); 22 Eki −135 → +97, 19 Kas −44 → +163 kaymıştı. 7 GB RAM + 10 GB swap ile `winner_study` geçti.

26 Kasım notu: o gün 846 seçim, Pons dışı 344; 19 Kas haftası 9 seçim −$44 (kötümser −99, eski +846); son 4 hafta 1/4
(+1.566, −418, +249, −44); 22 Eki +246 → −135 kaymıştı.

19 Kasım notu: tablo o gün 19 Kasım çalıştırmasıyla (833 seçim, Pons dışı 332; veri 18 Kasım sonuna kadar, 12 Kas haftası tam). 12 Kasım
çalıştırmasında aynı haftalar: 15 Eki +3.833, 22 Eki −155, 29 Eki +1.414, 5 Kas −181 — geçmiş haftalar yine kaydı (seçim
sayıları aynı, sonuçlar değişti; açık soru sürüyor). **12 Kas haftası (19 Kasım):** 5 Pons dışı seçim, +$221 → kaldı; bu
haftada "5x'te hepsini sat" Pons dışıyla +644 (geçerdi), yan kural 10 dk'da geri vermiş. Ana yöntem tam haftalarda 7/10;
**son 4 hafta 1/4** (+246, +1.566, −418, +221): haftada 5-15 seçim, fırsat azalmaya devam ediyor. Veri sağlığı: düşük gün
yok; 13-17 Kasım günde ~8-10 bin işlem (önceki hafta ~18 bin), 18 Kasım yine 16.725 — zincirde başka Fomo kontratı yok
(aynı iki çift), düşüş pazarın kendisi.

12 Kasım notu: tablo o gün 12 Kasım çalıştırmasıyla (806 seçim, Pons dışı 327; veri 11 Kasım sonuna kadar, 5 Kas haftası tam). 11 Kasım
çalıştırmasında aynı haftalar: 22 Eki +398 (15 seçim), 29 Eki +1.466 (16), 5 Kas yarım −61 (6). **Geçmiş haftaların
seçimleri aynı kalmadı** (yukarıdaki "değişmez" varsayımı tutmadı): 22 Eki'de 15 Pons dışı seçimin 3'ü değişti, 7,7x yapan
bir coin düştü → +398 → −155. Neden incelenmedi (fomo.db kurulumu / özellikler yeni günlerle değişiyor olabilir).
Ana yöntem tam haftalarda 7/9; **son 4 hafta 2/4** (+3.833, −155, +1.414, −181): pazar ince, haftada 8-15 seçim, işler kötüleşiyor.
Not (12 Kasım): oturum ortamında 8 GB RAM'le `winner_study` bellek yetmeyip öldü → 10 GB swap dosyasıyla geçti.

Eski yöntemle ilk tablo:

| Hafta | Seçim | Başlık net (en iyi hariç) | Yan kural | Kötümser | Sonuç |
|---|---|---|---|---|---|
| 22 Eki | 25 | +279 (−96) | +344 | +172 | kaldı |
| 29 Eki | 20 | +796 (+445) | +1.211 | +549 | geçti |
| 5 Kas (yarım) | 10 | −172 (−305) | −86 | −278 | — |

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

### 4.16d Aday yöntemler aynı sınavda (11 Kasım, devir iş 4)

Aynı 811 seçim (en iyi %5) ve aynı haftalar (`scorecard.py` yeni seçenekleri: `--only-pons 0|1`, `--risky` +
`--risky-hold 900`; haftalar filtreden önceki ilk seçimden; hafta "tam" = veri haftayı kapsıyor). %10 pay için 1.556
seçim (`profit_study` "2x" en iyi %10, 690 coinin olayı + derinliği ayrıca indirildi). Başlık varyantı (ölçülen derinlik +
havuz ücreti). Tam haftalar 8 (10 Eyl – 4 Kas); toplam = 8 tam haftanın net kâr toplamı.

| Aday | 5x: geçen / toplam | Yan kural: geçen / toplam | Kötümser 5x / yan | 15 Eki · 22 Eki · 29 Eki · 5 Kas (yarım), 5x |
|---|---|---|---|---|
| Taban (hepsi, %5) | 7/8, +27.527 | 7/8, +49.177 | 7/8 · 7/8 | +1.807 · +279 · +796 · −172 |
| **Sadece Pons dışı** (330 seçim) | 7/8, +19.514 | **7/8, +42.726** | **7/8 · 7/8** | +2.042 · +320 · +1.052 · −147 |
| Sadece Pons (481) | 3/8, +7.489 | 3/8, +6.916 | 1/8 · 1/8 | −225 · −39 · −255 · −25 |
| 15 dk riskli kuralı (botta açık) | 6/8, +20.770 | 6/8, +31.270 | 5/8 · 6/8 | +1.321 · −102 · +1.002 · −338 |
| Pons dışı + 15 dk | 7/8, +19.819 | 7/8, +41.953 | 7/8 · 7/8 | +1.041 · +302 · +1.064 · −325 |
| Pay %10 | 6/8, +24.452 | 7/8, +38.338 | 4/8 · 6/8 | +2.298 · +461 · +842 · −524 |
| Pay %10, Pons dışı | 7/8, +21.393 | 7/8, +46.478 | 5/8 · 7/8 | +2.485 · −134 · +795 · −386 |
| Pay %10 + 15 dk | 6/8, +25.033 | 6/8, +37.503 | 5/8 · 5/8 | +1.412 · +121 · +860 · −593 |

- **Pons dışı:** geçme sayısı aynı, toplam kâr erken haftalarda Pons'un katkısı kadar düşük; ama **son dört haftada
  tabandan iyi** (yan kuralla +4.798 ↔ +4.015) ve kötümser koşulda da 7/8. Pons tek başına son dört haftanın hepsinde zararda
  (kötümser 1/8) → Pons seçimleri artık sadece risk ekliyor. Yan kuralla 22 Ekim yine kalıyor (+398).
- **Yan kural ("5x'te yarısı, kalanı 10 dk"):** her adayda toplam belirgin yüksek, geçme sayısı aynı ya da daha iyi; son
  haftalarda da önde. Kazancın bir kısmı birkaç coinden (en iyi işlem hariç fark küçülüyor ama işaret aynı).
- **15 dk riskli kuralı:** sınavda zararlı (taban 7/8 → 6/8, toplam −$6.800; kötümser 5/8) → kaldırılmalı (bot hâlâ uyguluyor,
  `paper.hold5`). Not: bayrak çok gürültülü — seçimlerin %55'i "riskli" (§4.8'de %16), neredeyse hepsi "son havuzun hook'u
  yok": Fomo coinleri için başkalarının açtığı hook'suz çöp havuzlar son havuz oluyor. `owner()` bugünkü değer (düğüm geçmiş
  durumu tutmuyor; `scripts/risk_flags.py`).
- **%10 pay:** yoğun haftada kasa bitiyor (17 Eylül: 342 seçimin 303'üne para yetmedi, sınırsız kasayla +5.855) → 6/8; ince
  haftalarda daha çok işlem: yan kuralla 22 Ekim'i geçen tek aday (+1.133, en iyi hariç +597), ama 5 Kasım yarım haftada en
  kötü (−524) ve kötümser 5x 4/8. Kararlı değil.
- **Ortak sonuç:** hiçbir aday pazarın küçülmesini telafi etmiyor; son yarım hafta (5-10 Kasım) her adayda zararda.
  Dosyalar `veri` dalında `arastirma/2026-11-11/aday/`.

### 4.17 BNB'ye ilk bakış (10 Kasım, devir notu iş 2)

Veri: `veri` dalı `bnb/` → `scripts/bnb_trades.py` (Fomo ayaklarını Robinhood işlem veritabanı biçimine çevirir; $ =
işlemde executor'a giden en büyük USDC; BNB ile ödenen işlemlerde $ yok) → aynı `winner_study.py` / `profit_study.py` /
`scorecard.py`. Kullanılabilir günler 3-25 Ekim (26 Ekim'den sonra kör, B7). FDV yok (arz verisi yok, sütun sabit).

5. alıcı anları, ilk Fomo işlemi 3 Ekim 06:00 – 25 Ekim 12:00 (Robinhood: `arastirma/2026-11-10/winners.parquet`, aynı aralık):

| | Robinhood | BNB |
|---|---|---|
| 5. alıcıya ulaşan coin / gün | 138 | 145 |
| 3 sa'te 2x / 5x | %21,5 / %6,3 | %17,1 / %5,0 |
| 24 sa'te 2x / 5x | %28,7 / %9,5 | %21,3 / %6,6 |
| 3 sa'te 5x yapan coin / gün | 8,6 | 7,3 |
| havuz derinliği medyanı (Fomo işlemlerinden tahmin, çeyrekler) | $1.347 (340 – 3.831) | $929 (266 – 2.816) |
| 5. alıcıya kadar Fomo alımı medyanı / sonraki 3 sa | $226 / $287 | $232 / $235 |

Standart sınav (2x modeli walk-forward, en iyi %5, 10 Ekim'den; BNB modeli ilk test gününde sadece 7 günle eğitildi).
BNB'de zincir olayı yok (BNB RPC'si eski logları tutmuyor) → 3 saatlik çıkış son Fomo fiyatıyla (likidite çekilmesi
görülmüyor: **iyimser**). Kıyas için Robinhood aynı günler hem bu iyimser çıkışla hem zincirdeki gerçek çıkışla:

| Hafta | BNB (iyimser) | Robinhood (iyimser) | Robinhood (zincir) |
|---|---|---|---|
| 10-16 Eki | 45 seçim, −$110 | 55 seçim, +$3.121 | +$2.670 |
| 17-23 Eki | 27 seçim, +$84 (en iyi işlem hariç −$942) | 42 seçim, +$2.500 | +$1.205 |

- BNB 2 haftanın 2'sinde kaldı (5x'te yarısı kuralıyla da +$36 / +$84). Seçimlerin 3 sa'te 5x oranı %9 (Robinhood %22).
- Pons dışı ↔ flap.sh ayrımı BNB'de de aynı yönde (flap.sh işlem başı −$33, diğerleri +$35) ama örnek küçük.
- **Kullanıcı (10 Kasım): "Kapatmıyoruz, testi gerçekleştireceğiz"** → `fombnb` açık kalır, BNB sınavı tamamlanacak.
- **Robinhood modeli BNB'de** (`scripts/cross_chain_test.py`: her gün Robinhood'un o güne kadarki anlarıyla eğitilir, BNB
  anlarını puanlar; 5 Ekim'den, 139 seçim): 3 haftanın 3'ü kaldı (−$950 civarı, kasa bitiyor), seçimlerin %88'i flap.sh.
  Robinhood'un kalıbı BNB'ye taşınmıyor; BNB'nin kendi modeli daha iyi.
- **Düzeltme (10 Kasım, Fable'ın gözden geçirmesinde bulundu):** `scorecard.py` blok hızını Robinhood'a göre sabit
  alıyordu (9,93 blok/sn); BNB'de 2,22 → "3 saatlik çıkış" aslında ~13 saat sonraki Fomo fiyatıydı. `--bps 2.22` eklendi.
  Düzeltilmiş BNB kendi modeli, derinlik tahmininin katı (`--depth-scale`) ile: x1 −$88 / −$569 · x3 +$659 / −$344 ·
  x5 +$973 / −$287 · sonsuz derinlik +$2.062 / −$195. **İkinci hafta (17-23 Ekim) sonsuz derinlikte ve iyimser çıkışla
  bile zararda** → derinlik ne çıkarsa çıksın 2 haftanın en fazla 1'i geçiyor. Robinhood modeli düzeltmeyle de 3/3 kaldı
  (−$829 / −$921 / −$906). Seçimlerin tahmini derinlik medyanı BNB $1.632, Robinhood $4.018. Önceki "derinlik 3-5 katıysa
  2 hafta geçiyor" sonucu bu hatadan kaynaklanıyordu.
- Ayrıca çıkış iyimser (likidite çekilmesi görülmüyor) ve sadece 2 tam hafta var. **Sonuç: BNB henüz karar verilemez.**
  Geçmiş için gerçek derinlik ölçülemiyor (ücretsiz BNB RPC'leri ~1 saatlik log tutuyor); ileriye dönük ölçüm gerekir:
  toplayıcı her coinin 5. alıcı anında havuz rezervini ve sonraki 3 saatteki havuz olaylarını kaydetmeli (kullanıcıya
  soruldu). 10 Kasım'dan beri toplayıcı Fomo'nun yeni kontratını da görüyor (B7) → yeni haftalar gelecek.
- **Kullanıcı (10 Kasım): ileriye dönük ölçüm eklensin** → `rhscanner/bnb.py` izleme: 5. Fomo alıcısından 3 sa 15 dk
  coinin bütün Transfer'leri (`coin_xfer`) + o işlemlerin ham havuz logları (`venue_logs`, coin başına ~15 sn'de bir), gece
  gönderimine eklendi (`watch`, `coin_xfer`, `venue_logs`). Sunucuya kurulmadı (kullanıcı kurar).
- **Kullanıcı itirazı (10 Kasım): "BNB'de havuz verisi nasıl olmaz?"** — doğru: veri zincirde; sınır sadece toplayıcının
  ücretsiz node'u (publicnode ~1 saat log). Arşivli ücretsiz node adayları: dRPC (`bsc.drpc.org`), BlockPI, 1rpc, Ankr,
  NodeReal MegaNode (ücretsiz katman, anahtar ister). BscScan'in ücretsiz katmanı BNB için kapandı. Sunucudan deneme
  komutu kullanıcıya verildi; geçmişi veren node bulunursa 3-25 Ekim seçimleri geriye dönük gerçek derinlik ve çıkışla
  ölçülecek.
- **Gerçek verilerle sınav (11 Kasım).** NodeReal'in ücretsiz arşiv node'u çalıştı (sunucu `.env` `BSC_RPC_URL`);
  `scripts/bnb_backfill.py` 279 seçimin (kendi model en iyi %10 + Robinhood modeli en iyi %5) Transfer'lerini ve örnek
  işlemlerin havuz loglarını indirdi (veri dalı `arastirma/bnb-geri/`). `scripts/bnb_depth.py` çözdü → `events.jsonl`
  (gerçek çıkış fiyatı) + `depth.parquet` (ölçülen derinlik, mekan ücreti + vergi). Kapsam: alışta 268/279 (%96), çıkış
  %96, 5x anları %96; sınavda kendi model 75/81, Robinhood modeli 137/139 ölçülü. Ölçülen / tahmini derinlik medyanı 4,4
  (çeyrekler 2,4-89; Robinhood'da ~3,75). Vergi medyanı 0.
- Hata (bulundu, düzeltildi): flap.sh portalının kendi sold/reserve olaylarından hesaplanan curve fiyatı Fomo'nun 1/14'ü
  çıkıyordu. Portal her coin için V2 biçimli bir çift üzerinden işlem yapıyor; onun Sync rezervleri Fomo fiyatıyla %1 içinde
  (curve 0,99 · V2 0,99 · V3 1,00). Hatalı sürüm tek işlemde sahte +$6.7k "yan" kâr üretmişti.
- Sonuç (`scorecard.py --chain bnb --depth/--fees depth.parquet`, olaylar `events.jsonl`):

  | | 10 Ekim haftası | 17 Ekim haftası | tam hafta |
  |---|---|---|---|
  | Kendi model, 5x kuralı | +$1.929 (en iyi hariç +$1.537) GEÇTİ | −$538 KALDI | 1/2 |
  | Aynısı kötümser (derinlik x0,5, 30 sn) | +$1.581 | −$639 | 1/2 |

  Kendi modelde 81 seçimin 7'si 5x oldu (+$2.356), kalan 74'ü −$1.268. Robinhood modeli BNB'de 5x kuralıyla 0/3
  (−$58 / −$317 / −$911; kötümser 0/3); yan kural 1/3 (tek haftaya dayalı).
- **Aynı haftalarda Robinhood (kullanıcı sordu, 11 Kasım):** aynı sınav (ölçülen derinlik + ücret, `pool_depth.parquet`)
  10 Ekim haftası +$3.555, 17 Ekim haftası +$861 → 2/2 (kötümser +$2.904 / +$507, 2/2). Fark pazarın kendisinden çok
  seçimde: pazar geneli 5x oranı 6,3 % vs 5,0 % ama seçilenlerde Robinhood 23/106 (%22, kârlı işlem %48), BNB 7/81 (%9,
  kârlı %33). Robinhood'un kazancı Pons dışı (V4) coinlerden (71 işlem, 5x %28, ort +$74,5; Pons 5x %9, −$25); BNB'de bu
  ayrım yok (flap dışı da 5x %9). Muhtemel neden: BNB modeli 10 Ekim'de ~1 haftalık veriyle eğitildi (Robinhood 1 Eylül'den).
- **Yorum (Fable ile, 11 Kasım): ince veri, karar değil.** Öneri: BNB'de şimdilik işlem yok; `fombnb` toplamaya ve ileriye
  dönük izlemeye devam; Kasım ortasından itibaren 4+ yeni hafta birikince aynı sınav. Park etme kararı kullanıcının.
- **Kullanıcı kararı (11 Kasım): BNB araştırmadan çıktı, toplayıcı tamamen kapatıldı** ("Robinhood yeterli değil mi";
  BNB 3 Ekim'de "diğer zincirler" adımında sadece veri toplamak için eklenmişti). `install.sh` `fombnb`'yi durdurup siler,
  gece gönderiminden BNB çıktı; `bnb.db` sunucuda, `veri` dalında `bnb/` ve `arastirma/bnb-geri/` kalır.

### 4.6 Taze gün testi ve holder kriterleri (3 Ekim, §0 A1/A2)
**Taze gün testi** (`scripts/fresh_test.py`): sunucudaki kâğıt test modeli (`paper_model.json`, 1 Ekim 11:18'e kadarki
anlarla eğitildi) hiç görmediği 1 Ekim 11:31 – 3 Ekim 08:14 aralığında, botun yaptığı gibi (son 48 saatin en iyi
%2'si): 537 coin 5. alıcıya ulaştı, **11 seçim; 2x %80 (8/10, 1'i henüz 24 saat izlenmedi), 1 saatte 2x %55**;
hepsinin 2x oranı %41. Kasa $1000, 30 sn, iz: brüt 1,11x, masraflı 1,07x (~1,9 günde; haftalığa çevrilince ~1,3x).
Araştırmanın walk-forward en iyi %2'si: 2x %64, son haftası %67. → Görülmemiş günlerde **2x oranı araştırmayla
tutarlı**, kasa artışı hedefin (haftada 2x) altında; örnek çok küçük (11), kâğıt test sürdükçe büyüyecek.
Arşiv: 2 Ekim'in kalanı + 3 Ekim 08:14'e kadar `veri` dalına eklendi.

**Holder kriterleri** (`scripts/transfer_download.py` → `transfer_features.py <k=5>` → `scripts/holder_study.py`):
27.112 coinin ilk Fomo işleminden sonraki 1 saatlik bütün Transfer'leri (69 milyon). 5. alıcı anında: holder sayısı,
10 dk'daki artış, top10/top1 payı, geliştirici payı / dağıttığı, sniper payı, Fomo holder payı, 10 dk transfer.
Anın bloğu 5. alıcının kendi işleminden (zamandan tahmin edilen blok anı biraz erken alıyordu: sızıntı değil, eksik
bilgi). 1 saatten geç gelen anlarda bilgi boş (o anda bilinen bir koşul; anların %89'unda bilgi var).
Aynı 22 walk-forward gün (10 Eyl – 1 Eki), botun 20 kriteri ↔ 20 + 9 holder kriteri:

| Seçim | 2x (20 kriter) | 2x (+ holder) |
|---|---|---|
| en iyi %5 (günde ~25) | %54,6 | **%62,8** |
| en iyi %2 (günde ~10) | %64,0 | **%75,3** (en kötü gün %0 → %40) |
| en iyi %1 (günde ~5) | %67,7 | %78,5 |

Kasa (en iyi %2, 30 sn, iz, her hafta $1000'dan): 20 kriter masraflı 2,58x / 4,96x / 1,66x; + holder 1,83x / 4,59x /
1,69x (brüt 3,28/5,99/1,95 ↔ 3,40/5,59/1,96). → **Holder kriterleri 2x isabetini ~11 puan artırıyor ama haftalık kasa
sonucunu artırmıyor** (ilk haftada masraflı daha kötü). Uyarı: aynı test günlerinde bir karşılaştırma daha (çoklu
deneme). Canlıda her aday için lansmandan itibaren Transfer logları gerekir (RPC yükü, bildirimde birkaç sn gecikme).
Kullanıcı kararı (3 Ekim): kâğıt teste ikinci model olarak eklendi (§3). "Fomo holder payı" kriteri çıkarıldı:
ileride Fomo'ya gelen cüzdanları da sayıyordu (gelecek bilgisi) ve bot bütün Fomo cüzdan geçmişini bilmiyor; 8 kriterle
sonuç aynı (en iyi %2: 2x %74,5; haftalık masraflı 1,83x / 4,31x / 1,49x). Araştırma formülleri canlıyla eşitlendi
(anın kendi bloğu, 10 dk = 5.958 blok, arz yoksa sadece o ana kadarki mint'ler, sniper o ana kadar).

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
9. **Başarı brüttür** (kullanıcı kararı). Komisyon/kayma sadece 3. adımda "girseydik sonuç ne olurdu" için, kullanıcıyla
   birlikte kararlaştırılırsa.
10. **Eksik veri de bilgi taşır.** Bir özelliğin dolu ya da boş olması gelecekteki bir koşula bağlı olmamalı. Örnek
   (2 Ekim): arz sadece "toplam 20+ işlem gören" coinler için çekilmişti → FDV'nin boş olması "bu coin ölecek"
   demekti, modele gelecek sızıyordu. Arz artık 3 alıcıya ulaşan her coin için çekiliyor.

## 7. Veri ve araçlar

**Arşiv:** GitHub `veri` dalı, günlük parquet (1 Eylül'den bugüne aralıksız; 3-17 Eylül boşluğu 2 Ekim'de dolduruldu). Pump.fun: `solana/`, BNB: `bnb/` (sunucudan her gece).
Yeni oturumda araştırma veritabanını kurmak:
```
git fetch origin veri && git worktree add /tmp/veri origin/veri
python scripts/data_import.py /tmp/veri fomo.db
python scripts/fomo_supply.py fomo.db
python scripts/pons_launches.py fomo.db
```
**İşlenmiş dosyalar (12 Ekim'den):** `veri` dalında `arastirma/<gün>/` (`winners.parquet`, walk-forward seçimler,
5x seçimlerinin zincir olayları; içerik `arastirma/README.md`) → yeni oturumda `winner_study` / `profit_study` /
zincir indirmesi gerekmeden kullanılır (yeni günler için yine üretilir). Kurulum ~25 dk (çoğu arşiv sonu – bot
günleri boşluğunun zincirden indirilmesi, `retrain.py`).
Yeni günler: `fomo_download.py <gün> yeni.db` → `data_merge.py yeni.db fomo.db` → `data_export.py fomo.db /tmp/veri`
→ veri dalına commit/push. Araştırma venv'i: `numpy pandas pyarrow scikit-learn`.

**Robinhood yeni günler (3 Ekim'den, §0 D8):** bot gördüğü her Fomo işlemini `rhscanner.db` `fomo_log`'a yazar; gece
gönderimi `robinhood/<gün>/trades.csv.gz` (3 günden eskisi botun DB'sinden silinir). Araştırmada:
`python scripts/solana_import.py /tmp/veri fomo.db --chain robinhood` (sadece son bloktan sonrası; parquet arşivle bot
günleri arasında boşluk varsa `retrain.py` zincirden indirir).
**Haftalık yeniden eğitim:** (oturum diski ~30 GB: takas dosyası ≤4 GB; 15 Ekim notu §4.12) `python scripts/retrain.py <çalışma klasörü>` → veri, 5. alıcı anları, holder özellikleri,
iki model (`paper_model.json`, `paper_model_h.json`; JSON = sklearn ve canlı kriter = araştırma kontrolleriyle). Sonra
testler, `fresh_test.py` ile son günler, commit/push, kullanıcıya sunucu güncellemesi. (22 Ekim: `transfer_features.py` belleği aşarsa coinleri parçalara böl.) Kâğıt test yeniden başlatmada
kaybolmaz ama karne model değiştiği andan sonrası için ayrı okunmalı (`/karne <saat>`).

**Betikler (`scripts/`):**

| Tür | Betik | Ne yapar |
|---|---|---|
| Veri | `fomo_download.py` | Zincirden bütün Fomo işlemleri (günde ~300k) |
| Veri | `data_merge.py` | Yeni indirilen işlemleri ana veritabanına ekler |
| Veri | `data_export.py` / `data_import.py` | `veri` dalı arşivi |
| Veri | `fomo_supply.py` | Coin arzları (FDV için) |
| Veri | `pons_launches.py` | Bütün Pons lansmanları (token, curve, geliştirici) |
| Araştırma (BNB) | `cross_chain_test.py` | Bir zincirde eğitilen modelle diğer zincirde walk-forward seçim (§4.17) |
| Veri (BNB) | `bnb_backfill.py` / `bnb_depth.py` | Sunucuda arşiv node'undan seçimlerin havuz verisi / onu derinlik, ücret ve çıkış fiyatına çözer (§4.17) |
| Veri (BNB) | `bnb_trades.py` | `veri` dalındaki `bnb/` günlerini işlem veritabanı biçimine çevirir (winner_study / profit_study / scorecard aynen çalışır, §4.17) |
| Veri (pump.fun) | `solana_import.py` | `veri` dalındaki `solana/` günlerini araştırma veritabanına yükler (toplayıcı: `rhscanner/solana.py`, gece gönderim: `rhscanner/solana_export.py`) |
| Veri | `transfer_download.py` | Coinlerin ilk saat token transferleri (holder özellikleri) |
| Araştırma (2. adımın temeli) | `winner_study.py` | Fomo 3./5./10./20. alıcı anları + özellikler + sonraki zirve |
| Araştırma | `transfer_features.py` | Bu anlara holder özellikleri ekler (`<k>` seçilebilir; anın kendi bloğu; 1 saatten geç anlar boş) |
| Araştırma (§0 A1) | `holder_study.py` | Holder kriterleri modele katkı sağlıyor mu: aynı walk-forward, 2x oranı + kasa simülasyonu |
| Eğitim (§0 D8) | `retrain.py` | Haftalık: arşiv + bot günleri → anlar → holder özellikleri → iki modelin dışa aktarımı |
| Araştırma (3. adım) | `exit_study.py` | Çıkış kuralları / seçim / tutar ızgarası, hafta hafta masraflı; final sınavı günleri ayrık |
| Araştırma (A8) | `pump_rise.py` | pump.fun yükseliş modeli, walk-forward (gün gün), en iyi %1/2/5 |
| Araştırma (A8) | `pump_sim.py` | pump.fun seçimlerinin işlem simülasyonu, çıkış değeri curve rezervlerinden |
| Araştırma (A8) | `pump_profit.py` | pump.fun kâr hedefli model (kural sonucuna göre regresyon) ↔ 2x modeli |
| Araştırma (A8) | `pump_lab.py` | pump.fun strateji laboratuvarı: her coin, her 10 dk'lık an; özellikler + 144 çıkış kuralının masraflı sonucu (§4.5e) |
| Test (A8) | `pump_forward.py` | Donmuş hacim patlaması kuralının günlük ileri testi (§4.5e), `research/pump_forward.csv` |
| Veri (A8) | `pump_fetch.py` | pump.fun API'sinden seçilen coin/pencerelerin tüm-pazar işlemleri (her cüzdan), kaldığı yerden devam |
| Araştırma (B4) | `risky_picks.py` | Riskli seçimler (hook yok / sahip var) 5x kuralında: süre seçenekleri, 5x → çekilme süresi |
| Araştırma (B4) | `pick_flags.py` | Seçimlerin havuz hook'u (Initialize) + owner (security_study) → risk bayrakları |
| Araştırma (A10) | `exit_truth.py` | Seçimlerin çıkış anındaki gerçek fiyatı: curve + V4 havuzlarındaki bütün işlemler, net likidite çekilmesi |
| Araştırma (A10) | `exit_truth_rules.py` | Çıkış kuralı taraması, gerçek çıkış değeriyle; Pons / güven puanı filtreleri |
| **Standart sınav** | `scorecard.py` | Kullanıcının test ölçütü: haftalık kasa, sabit tutar, alış gecikmesi, dolar hedefi; her yöntem bununla ölçülür (§4.16) |
| **Standart sınav** | `pool_depth.py` | Seçimlerin havuz derinliği + ücreti zincirden (§4.16b); `--reuse` eski ölçümü kullanır, sadece yeni seçimler ölçülür |
| **Standart sınav** | `risk_flags.py` | Botun rug bayrağı (son havuzun hook'u + bugünkü `owner()`) seçimler için → `scorecard.py --risky` (§4.16d) |
| **Haftalık görev** | `weekly_exam.sh` | Sınavın tamamı tek komutla (veri → seçimler → zincir olayları → derinlik → karne; `PUSH=1` `veri` dalına `arastirma/haftalik/`), §4.16c |
| Araştırma (B6) | `after5x.py` | 5x'ten sonra satış kuralları (hemen / yarısı + T dk / T dk / iz), zincirdeki gerçek fiyatla; `--fetch` 5x yapanların zincir olaylarını indirir |
| Araştırma (B6) | `share5x.py` | Seçim payı (en iyi %2 / %2-5 / %5-10 dilimleri) 5x kuralıyla, zincirdeki 3 saat değeriyle; `--fetch` |
| Araştırma (A10) | `exit_truth_delay.py` | 5x kuralında satış gecikmesinin etkisi; Fomo 5x'inin zincirde doğrulanması |
| Araştırma (pump.fun, A8) | `pump_study.py` | pump.fun yeni coinlerinin 3./5./10. Fomo alıcısı anları, kriterler, 2x / tuzak / mezuniyet |
| Test (§0 A2) | `fresh_test.py` | Kâğıt test modeli görmediği günlerde (bot gibi seçim, 2x oranı, kasa simülasyonu); `--bot-bar` botun eşiğiyle birebir (ince pazarda sabit başlangıç eşiği) |
| Test (§0 D8) | `weekly_exam.py` | Haftalık final sınavı: seçimler botun kuralıyla (5x / 3 sa, riskli 15 dk) + 5x/3 sa, yan kural, 2x; gerçek çıkış değeri, kasa lo/hi, en iyi işlem hariç |
| Araştırma | `rise_detect.py` | "Ciddi yükseleni ayırabiliyor muyuz" raporu |
| Araştırma (1. adım) | `sell_probe_study.py` | V4 satış simülasyonu: bildirim anında ve 1/6/24 saat sonra satılabiliyor mu |
| Araştırma (3. adım) | `wave_study.py` | İkinci dalga anları (1 saatlik coin, 30 dk sessizlikten sonra 5 dk'da 5+ alıcı) |
| Araştırma (3. adım) | `profit_study.py` | Modeli işlemin net getirisiyle eğitir; 2x / kâr>0 / getiri modelleri hafta hafta |
| Simülasyon (3. adım) | `trade_sim.py` | Kullanıcının kurallarıyla işlem simülasyonu: gecikme, masraf, şans kontrolü, hafta hafta |
| Araştırma (2. adım) | `rise_study.py` | Bildirim anları, kriterler tek tek (eğitim/test), hepsi birlikte günlük yeniden eğitilen model |
| Kontrat | `compile_contracts.mjs` | `contracts/` derlemesi (solc 0.8.26, viaIR) |
| Araştırma (1. adım) | `trust_export.py` | Güven puanı modelini eğitir → `rhscanner/trust_model.json` |
| Araştırma (1. adım) | `security_study.py` | Güvenlik kontrolleri ↔ tuzak (rug/satılamayan) ve 2x; `report` modu tabloyu basar |

**Git dalları:**

| Dal | Ne |
|---|---|
| `claude/fomo-coin-scanner-app-mhz9rk` | **Asıl proje dalı.** Sunucu buradan kurulur. |
| `ccr-...` / `claude/...` | Oturum dalları; her değişiklik bunlara ve asıl dala birlikte gönderilir. Silinmiyorlar (kullanıcı kararı). |
| `veri` | Araştırma verisinin arşivi (günlük parquet). |
| `main` | GitHub'ın boş ilk dalı, kullanılmıyor. |

## 8. Eski devir notları (tarihçe; 11 Ekim – 10 Kasım)

**Kullanıcı ilkesi (10 Kasım, denetimden sonra): "Amacım test yapmak — kârlı bir yöntem bulabilir miyiz. Bot, kurulum ve canlıya
geçiş ikincil. Önce testte tatmin edici sonuç, sonra canlı."** → gerçek parayla deneme önerilmez; iş = test düzeneği + yöntem
adaylarının sınanması.

**Test ölçütü (kullanıcı, 10 Kasım) — her yöntem bununla ölçülür (`scripts/scorecard.py`):** haftalık kasa **$1.000** (kullanıcı "b": $500 kasa $100'lık işlemle ilk 5-7 işlemin şansına kalıyordu; $1.500 yanında gösterilir), işlem başı
**$100**, alış gecikmesi **10 sn** (ileride otomatik işlem düşünülüyor; kullanıcının tepki süresi etken değil), masraflar dahil,
görülmemiş haftalar; **geçme: haftada en az +$500 net** (eski "haftada kasa 2x" hedefinin yerine). Canlıya geçiş ancak testte
tatmin edici sonuçtan sonra.

**Denetim (10 Kasım, kullanıcı istedi): `DENETIM.md`** — neyi yanlış yaptık, neyi atladık, önerilen yol (gerçeklik testi, dolar
hedefi, BNB'ye bakış, bot alarmı, sadeleştirme). Kullanıcının kararı bekleniyor; yeni işler bu rapora göre seçilecek.

**(Eski) devir, 11-12 Ekim:**

**Nerede kaldık:** Robinhood botu kâğıt testte (`/canli` kapalı), tek kârlı motor (görülmemiş günlerde 5x kuralıyla
haftada ~1,6-1,7x). **B4 sunucuda (11 Ekim):** riskli seçimde (havuzda hook yok / sahibi launchpad dışı) 5x süre sınırı
15 dk + bildirimde rug uyarısı. **Kullanıcı kısıtı:** Türkiye'den Robinhood erişimi yok → sadece Fomo'da yayınlanan
coinlerde işlem. Kullanıcı ilkesi (10 Ekim): "kâr etmeyeni kâr ettirmeye çalışma, geç; amaç kâr edeni bulmak".
pump.fun (§4.5e): yeni coinler ve büyük coinler kârsız (bırakıldı); mezuniyet sonrası "hacim patlaması" kuralı günlük
ileri testte (9-11 Ekim: 51 işlem, işlem başı 1,00 / 1,04 / 1,06x) — ~1 hafta (≈17 Ekim) kâr yoksa Routine kapatılır.

**B5 kapatıldı (kullanıcı, 12 Ekim: "buradan sonuç çıkmayacak, kârlı olana odaklanıp geliştirme yapalım"):**
tüm-pazar kriterleri ön sonuçta belirgin iyileşme vermedi (§4.9); indirme yarım bırakıldı, betikler (`rh_market.py`,
`market_study.py`) duruyor. **Sıradaki iş (B6):** kârlı motorun (Robinhood, 5x kuralı) geliştirilmesi; ilk yön 5x'ten
sonra satış (§4.10) → kâğıt teste yan kural eklendi (kullanıcı "ekle"; sunucuya kurulması gerekiyor); hız ölçümü
yapıldı (§4.11, kayıp yok); seçim payı %10 yarım kaldı (§4.11, kullanıcı "bi duralım", 12 Ekim). İşlenmiş araştırma dosyaları artık `veri` dalında `arastirma/2026-10-12/` (§7).

**11 Ekim gece (yeni sohbet):** iki Routine bu sohbete taşındı (artık her çalışma yeni oturum açar, depoyu kendi klonlar):
haftalık yeniden eğitim `trig_01FWthyECauW2xYUgpiRz1u5`, günlük pump.fun `trig_01FWwy5Q52vcrrTCfKxohadr`; eskileri kapalı.
B5 ön sonucu §4.9 (belirgin iyileşme yok) → 12 Ekim'de kapatıldı.

**15 Ekim (haftalık Routine):** geçen haftanın modellerinin final sınavı (8-15 Ekim, görülmemiş): botun kuralıyla
(5x ya da 3 sa, riskli seçimde 15 dk) **ana 1,92-1,96x/hafta ↔ holder 2,04-2,07x** (57 / 58 seçim, 36'sı ortak; en iyi
işlem hariç 1,64 ↔ 1,74) — hedefe (haftada 2x) ilk kez yakın; fark gürültü düzeyinde, iki haftada ana önde (1,57 × 1,92 ↔
1,25 × 2,04) → öneri: gerçek bildirim **ana modelde kalsın** (kullanıcı kararı bekleniyor). İki model 14 Ekim'e kadarki
veriyle yeniden eğitildi (holder'da 18-29 Eylül disk yüzünden eğitim dışı, §4.12); sunucuya kurulacak.

**22 Ekim (haftalık Routine, §4.13):** 15-22 Ekim final sınavı (görülmemiş), botun kuralıyla **ana 1,37-1,53x ↔ holder
1,32-1,45x** (55 / 43 seçim, 29'u ortak) — geçen haftadan (~2x) belirgin düşük; üç hafta birlikte ana 1,57 × 1,92 × 1,37 ≈ 4,1
↔ holder 1,25 × 2,04 × 1,32 ≈ 3,4 → **öneri: ana modelde kal**. Bu hafta riskli seçimlerde 15 dk kuralı iki modelde de
zararlı (5x/3 sa herkes: ana 1,53-1,89, holder 1,57-1,65) ve yan kural "5x'te yarısı, kalanı 10 dk" belirgin önde (ana
1,86-2,07, holder 2,08-2,26) → B4 / B6 kararlarına veri. İki model 21 Ekim'e kadarki veriyle yeniden eğitildi (holder artık
tam veriyle); sunucuya kurulacak.

**29 Ekim (haftalık Routine, §4.14) — önce bunu oku:** **Fomo 26 Ekim ~14:00 UTC'de işlemlerini yeni bir kontrat
çiftine taşıdı** (entry `0x5567954c…`, executor `0x0729e2a4…`; aynı olay, aynı ayaklar; ilk işlem 22 Ekim 17:44, BNB'de de
aynı adresler). Bot eski çifti izlediği için 26 Ekim öğleden beri neredeyse hiç işlem görmedi (gece arşivi 25 Ekim 51 bin
→ 27 Ekim 32 işlem; kâğıt test, `/karne`, BNB toplayıcı kör). **Düzeltme asıl dalda (29 Ekim, §0 B7):** bot, BNB toplayıcı ve
`fomo_download.py` iki çifti okuyor; kullanıcıya sunucu güncellemesi gönderildi. Araştırma DB'sinde 22 Ekim 17:44'ten
sonrası zincirden yeniden indirildi. Pazar da küçüldü: günde ~60-70 coin 5. alıcıya ulaşıyor (önce ~150) → 48 saatte
300'den az puan, bot sabit başlangıç eşiğiyle seçiyor (günde ~1-3 seçim). 22-28 Ekim final sınavı: **ana 0,90-0,92x ↔
holder 0,88-0,89x** (11 / 18 seçim; 5x sadece 1-2 coin) → dört hafta ana ≈ 3,7 ↔ holder ≈ 3,0, **öneri: ana modelde kal**.

**5 Kasım (haftalık Routine, §4.15) — önce bunu oku:** **Bot hâlâ kör:** gece arşivinde 29 Ekim – 4 Kasım günde 10-35 işlem
(normali 15-45 bin) → B7 düzeltmesi sunucuya kurulmamış (zincirde Fomo'nun yeni çifti çalışıyor; eski çiftte 10 dk'da 9, yenide
203 olay). Kâğıt test ve `/karne` bu günlerde boş; sınav ve eğitim zincirden indirilen veriyle (29 Ekim – 5 Kasım 189 bin işlem).
29 Ekim – 4 Kasım final sınavı (botun eşiği, `fresh_test.py --bot-bar`; botun kuralı `weekly_exam.py`): **ana 1,31x ↔ holder
1,47x** (50 / 44 seçim, 31'i ortak; en iyi işlem hariç 1,15 ↔ 1,29). Yan kural (5x'te yarısı, kalanı 10 dk) yine önde: ana 1,54,
holder 1,73. Beş hafta: ana ≈ 4,9 ↔ holder ≈ 4,4 (son üç hafta holder 1,72 ↔ ana 1,63) → öneri: ana kalsın, holder bir hafta daha
önde biterse holder'a geç. İki model 4 Kasım 05:54'e kadar yeniden eğitildi; sunucuya kurulacak (B7 ile aynı komut).

Ertelenenler: A8 pump.fun ileri test kararı (~17 Ekim, gecikti), A9 veri dalı (~1 Kasım, **tarih geçti — kullanıcıya soruldu**), A7 Base, K3 token (Aralık sonu).
<!-- ARSIV: PROJE.md (son) -->

# `CLAUDE.md`'nin eski "Proje durumu" bölümü (22 Aralık 2026'ya kadar)

## Proje durumu → `PROJE.md`
**Yeni sohbette ilk iş: `PROJE.md` başındaki "Yeni sohbete devir (10 Kasım)" bölümü** (amaç = test; test ölçütü; nerede
duruyoruz; sıradaki işler; araştırma ortamını kurma). Denetim raporu: `DENETIM.md`. **10 Kasım'dan beri amaç: kârlı yöntemi
testle bulmak (`scripts/scorecard.py`: kasa $1.000, işlem $100, 10 sn, haftada ≥ +$500); bot ve canlı ikincil** — aşağıdaki
eski "adım adım bot" anlatımı tarihçedir.
**Önce `PROJE.md`'yi oku**: amaç, botun şu anki hali, kanıtlanmış bulgular, denenip bırakılanlar, ölçüm kuralları,
betiklerin durumu ve yol haritası orada (tek özet; bu dosyada tekrarlanmaz). Her önemli bulgu/karar sonrası
`PROJE.md` güncellenir.
Kısaca (2 Ekim, yeniden hizalama): bot yeni Fomo coinlerinden **yükselme ihtimali en yüksekleri** bulur, güvenlik
taramasını geçemeyenleri sessizce eler, kalanları **güven puanı + 2x ihtimali (nedenleriyle)** olarak bildirir; coin
bildirim fiyatının 5x'ine ulaşınca "5x oldu, sat", 3 saatte ulaşmazsa "süre doldu" der (9 Ekim'den beri satış kuralı 5x; seçim ölçüsü hâlâ 2x). Alım-satım kararı kullanıcının; bot işlem yapmaz.
**Adım adım ilerlenir, her adım sonunda kullanıcıyla durulur** (`PROJE.md` §2): 0 temizlik · 1 güvenlik kriterleri ·
2 yükseliş kriterleri (backtest) · 3 simülasyon (karar kapısı) · 4 bot · 5 canlı izleme. Adımı atlama, hızlıca sonuca
koşma; kriterler kesinleşmeden bota dokunma. **Kapsam:** bot Robinhood Chain'de (kâğıt test); 3-9 Ekim arası öncelik
pump.fun'du; araştırması kârsız çıktı (`PROJE.md` §4.5d) → **9 Ekim'den beri odak Robinhood iyileştirmeleri** (kullanıcı:
"pump.fun'u bekletelim, Robinhood'a odaklanalım"); pump.fun ve BNB verisi sunucuda toplanmaya devam ediyor, pump.fun
araştırması ve Base ertelendi — **her adım sonunda kapsamı ve ertelenenleri hatırlat**. **9 Ekim akşamı kullanıcı pump.fun'u
yeniden açtı ve öncelik yaptı** ("kârlılık için pump.fun şart, dar havuzdayız") → `PROJE.md` §4.5e (strateji
laboratuvarı, pump.fun'un ücretsiz tüm-pazar API'si). "Bot alıp 1 saat tutar" / $ kâr / kayma araştırması hedef dışıydı, bırakıldı.
Kullanıcı kararları: sadece ücretsiz kaynak (X API yok), Fomo "thesis" yazıları kullanılmaz, karar sadece zincir verisiyle.

<!-- ARSIV: PROJE.md §4.16c ve §4.16f, 23 Aralık 2026 denetiminden önceki tam metin -->
# `PROJE.md` §4.16c ve §4.16f (23 Aralık 2026'ya kadar; rakamlar satış kontrolü olmadan, §4.16f'nin DÜZELTME maddesi hariç)

### 4.16c (23 Aralık öncesi) Haftalık sınav (11 Kasım, devir iş 3)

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


### 4.16f (23 Aralık öncesi) Zarara dönmeyen seçim arayışı (21-22 Aralık, kullanıcı: "kâr azalabilir ama zarara dönmemeli")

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


<!-- ARSIV: DENETIM.md 10 Kasım 2026 -->
# `PROJE.md` "Nerede duruyoruz" ve §4.16c-§4.16j (31 Aralık 2026'ya kadar; birebir kopya)

31 Aralık'ta `PROJE.md` kısaltılırken alındı. §4.16c tablosunun eski satırları 23 Aralık denetimindeki tek tohumlu modelden (güncel tablo 10 tohumlu model, `PROJE.md` §4.16c). §4.16e'deki karne rakamları satış kontrolü olmadan (şişik).

### Nerede duruyoruz (31 Aralık sabahı)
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

### 4.16c (tam metin, 31 Aralık) Haftalık sınav (11 Kasım, devir iş 3)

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

### 4.16e (tam metin, 31 Aralık) Sonuçlar neden eksiye döndü (17 Aralık, kullanıcı sordu)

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

### 4.16f (tam metin, 31 Aralık) Zarara dönmeyen seçim arayışı (21-22 Aralık, kullanıcı: "kâr azalabilir ama zarara dönmemeli")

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

### 4.16g (tam metin, 31 Aralık) "2x ve satılabilir" etiketi (23 Aralık, kullanıcı "ok")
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

### 4.16h (tam metin, 31 Aralık) Aynı veriyle aynı sonuç (25 Aralık, kullanıcı: "aynı verilerle aynı sonuçları almamız gerekli")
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

### 4.16i (tam metin, 31 Aralık) Bot karneyle aynı ölçüde (28 Aralık, kullanıcı: "her şeyi düzeltelim, hazır olsun")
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

### 4.16j (tam metin, 31 Aralık) Satılamayanları sıralamadan önce elemek (31 Aralık, kullanıcı "ok")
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

# Eski denetim: Proje denetimi (10 Kasım 2026)

Kapsam: 24 Eylül'den bugüne bütün çalışma (248 commit, `PROJE.md`, haftalık sınavlar, sunucu durumu). Amaç: neyi yanlış
yaptık, neyi atladık, daha kârlı bir yola nasıl döneriz. Sayılar `PROJE.md`'deki ölçümlerden ve bugün yapılan iki kısa
kontrolden (§5) geliyor.

### 1. Kısa hüküm

- **Elimizde gerçek bir sinyal var ama gerçek para ile hiç sınanmadı.** Yedi haftadır bütün kâr rakamları simülasyon.
- **Sinyal küçük ve küçülüyor.** Görülmemiş beş haftada kasa haftada 1,57 → 1,92 → 1,37 → 0,91 → 1,31x (ortalama ~1,4x);
  bu, işlem başına $10-40 ile ve her hafta $1.000'dan yeniden başlayan bir hesap. Tutar büyüdükçe kâr eriyor (§2.2).
- **En büyük kayıp araştırmada değil, işletmede oldu:** bot 15 gün kör kaldı, kimse fark etmedi.
- **Hedef ("haftada kasayı 2x") gerçekçi değildi** ve bizi bir ay boyunca yan yollara (pump.fun, tüm-pazar) sürükledi.
- Önerilen yön: önce küçük parayla **gerçeklik testi**, sonra dürüst bir hedefle devam / bırak kararı; havuzu büyütmek
  için elimizde duran **BNB verisine** bakmak; işletmeyi alarm ile sağlamlaştırmak; projeyi sadeleştirmek (§6).

### 2. Yanlış gidenler (önem sırasıyla)

### 2.1 Hiç gerçek işlem yapılmadı
`/canli` hiç açılmadı ("henüz istediğimiz seviyede değiliz"). Sonuç: şu üç şeyi hâlâ bilmiyoruz ve hepsi kârı belirliyor:
- Bildirimden sonra gerçekte kaç saniyede alabiliyorsunuz (simülasyon 30 sn varsayıyor; 60 sn üstü zararlıydı).
- Fomo'nun gerçek komisyonu ve kayması (simülasyon: %0,5, en az $0,95, kayma tahmini — gerçek işlemle doğrulanmadı).
- Günün kaç bildirimine yetişebiliyorsunuz (bildirimler günün her saatinde geliyor; kazancın çoğu birkaç coinden).

Kâğıt test "seviyeye gelince açarız" diye bekletildi; ama seviye, ancak gerçek işlemle ölçülebilecek şeylere bağlı.

### 2.2 Hedef ve ölçü yanıltıcıydı
- "Haftada kasa 2x" bileşik olarak imkânsız bir hedef (yılda 2⁵²). Ölçümüz de bileşik değil: her hafta $1.000'dan başlıyor,
  işlem başına kasanın %1-4'ü ($10-40). Yani "1,31x" ≈ **o hafta ~$300 kâr**, katlanarak büyüyen bir şey değil.
- **Kapasite sınırı hiç hesaba katılmadı.** Seçilen coinlerin havuz derinliği ortanca ~$3.000 (dörtte biri $1.200'ün
  altında). Bugünkü hesap (§5): 5x yapan bir seçimde net çarpan $20-40 tutarda ~4,3-4,4x, $100'da 3,9x, $250'de 2,9x,
  $500'de 1,9x, $1.000'da zarar. → Strateji işlem başına ~$100-250'den fazlasını taşımıyor; **gerçekçi tavan haftada
  birkaç yüz dolar**, o da bildirimlere 7/24 yetişilirse.
- Bu tavan baştan konuşulsaydı "seviyeye gelmedi" diye beklemek yerine ya küçük parayla başlanır ya da proje daha erken
  yeniden yönlendirilirdi.

### 2.3 Pazar küçülürken aynı gölde kaldık
Fomo'da 5. alıcıya ulaşan yeni coin: Eylül 2. hafta günde ~1.000 → Eylül sonu ~310 → 5-11 Ekim ~150 → Ekim sonu ~60-70 →
Kasım başı 26-75. 3 saatte 5x yapanların oranı da %11 → %6. Araştırmanın Eylül sonucu (haftada ~3,1x) ile Ekim
sınavları (~1,4x) arasındaki farkın büyük kısmı bu. Model iyileştirmeleri bu düşüşü telafi edemez.

### 2.4 Kâr dar ve kırılgan bir kaynaktan geliyor
- Kazanç "riskli" (pompala-çek) coinlerden: son sınavlarda riskli seçim işlem başı 1,2-1,8x, normal seçim 0,44-1,07x
  (son hafta normal seçimler net zararda).
- Haftada 7-13 coin 5x yapıyor; sonuç bunlara bağlı. "En iyi işlem hariç" her hafta 0,15-0,3 düşüyor. Beş haftalık örnek
  bir kuralı ya da modeli ötekinden ayırmaya yetmiyor (ana ↔ holder, 15 dk kuralı, yan kural kararlarının hepsi gürültü
  düzeyinde farklara dayanıyor).

### 2.5 İşletme: kör uçuş
- **Bot 26 Ekim – 10 Kasım arası kördü** (Fomo kontrat değiştirdi). Sorun 3 gün sonra bulundu, düzeltme 29 Ekim'de
  hazırdı ama 12 gün kurulmadı. Kâğıt testin en değerli haftaları kayboldu.
- Solana gece gönderimi 27 Ekim'den beri bozuktu; 14 gün fark edilmedi.
- pump.fun günlük görevi 20 Ekim'den sonra hiç yeni sonuç üretmedi ama üç hafta her gün çalıştı (boşa kullanım);
  "17 Ekim'de kâr yoksa kapat" kuralı 24 gün gecikti.
- Kök neden: **botta alarm yok** ve otomatik görevlerin raporları sizin görmediğiniz oturumlara yazılıyor. Kararlar
  (ana/holder) dört hafta üst üste soruldu, cevapsız kaldı — soru size ulaşmadı ya da anlaşılır sorulmadı.

### 2.6 Canlı kâğıt test (planın 5. adımı) fiilen yürümedi
`/karne` en son 9 Ekim'de değerlendirildi. Haftalık "final sınavı" botun kendi canlı seçimleri değil, zincir verisiyle
araştırmanın tekrarı. 9 Ekim'de karne sınavdan düşüktü (1,06x ↔ 1,20-1,27x); botla araştırma arasındaki bu fark bir daha
ölçülmedi.

### 2.7 Dağılma
- pump.fun: 3 Ekim'de öncelik, 9 Ekim'de beklet, aynı akşam yeniden aç, 10 Kasım'da kapat. ~1 ay veri toplama, günlük
  görev, çok sayıda deneme → sonuç 1,00x.
- Tüm-pazar kriterleri (B5): yarım veriyle kapatıldı.
- Bu sırada **BNB verisi 3 Ekim'den beri toplanıyor ve hiç incelenmedi** (o gün Fomo'nun BNB işlem hızı Robinhood'un ~2
  katıydı). Base'in geçmişi ücretsiz indirilebiliyor, hiç indirilmedi.

### 2.8 Aşırı uyum ve aceleyle bota giren kurallar
- 3 Ekim gecesi onlarca varyant aynı 22 günde karşılaştırıldı (belgede uyarı var); Eylül rakamları iyimser çıktı.
- "Riskli seçimde 15 dk" kuralı iki haftalık veriyle bota kondu; sonraki dört sınavın ikisinde zararlı, birinde nötr.
  Raporlarda yazıldı ama karar alınmadı; kural hâlâ botta.

### 2.9 Ölçülmeden süren maliyetler
- Haftalık yeniden eğitimin fayda sağladığı hiç sınanmadı (dondurulmuş model ↔ yeniden eğitilen). Her hafta 1,5-2 saatlik
  oturum; en pahalı kısmı holder modelinin transfer indirmesi (~75 dk).
- Holder modeli beş haftada ana modele üstünlük göstermedi (kasa ~4,4 ↔ ~4,9), ama her hafta eğitiliyor ve soruluyor.

### 2.10 Belge ve iletişim
`PROJE.md` 1.040 satır; açık işler tablosundaki satırlar paragraflarca uzun. Yeni oturumlar için pahalı, sizin için
okunmaz. Kararlar çoğu zaman teknik dille soruldu ("ana ↔ holder").

### 2.11 Güvenlik notu
GitHub deposu **herkese açık**. İçinde sunucu IP'si, kullanıcı adı, bütün strateji ve veri var. Şifre/anahtar yok (token
sadece sunucuda), ama deponun gizli yapılması düşünülmeli (gizli olursa sunucunun güncelleme ve veri gönderimi için
token ayarı gerekir).

### 3. Doğru yapılanlar (korunmalı)
- Gelecek sızıntısı avı ve ölçüm kuralları (§6): sahte sonuçların çoğu yakalandı.
- Çıkış değerinin zincirdeki gerçek fiyattan ölçülmesi (likidite çekilmesi = 0): "şimdiki kural kârlı" yanılgısını bozdu.
- Görülmemiş günlerde haftalık sınav: Eylül iyimserliğini düzelten şey bu.
- Kanıt yokken `/canli`'yi büyük parayla açmamak; kârsız işleri (pump.fun, B5) sonunda kapatmak.

### 4. Atlananlar (özet)
1. Küçük parayla gerçek işlem testi. 2. Kapasite / dolar cinsinden hedef. 3. Bot alarmı. 4. BNB ve Base incelemesi.
5. Botun canlı seçimleri ↔ araştırma karşılaştırması. 6. Yeniden eğitimin ve holder modelinin fayda testi.
7. 15 dk kuralının yeniden kararı. 8. Sadece riskli seçimlerle işlem yapmanın sınanması (riskliyi elemek sınandı, tersi
sınanmadı).

### 5. Bugün yapılan iki kontrol
(Veri 3 Eylül – 12 Ekim, 22.570 an; walk-forward, 10 Eylül'den.)
- **Modeli doğrudan "3 saatte 5x" etiketiyle eğitmek işe yaramıyor:** en iyi %5'te 5x oranı 2x modeliyle %23 / %23
  (Eylül / Ekim), 5x modeliyle %25 / %22. Yani "yanlış hedefi öğretiyoruz" bir kaldıraç değil.
- **Kapasite:** §2.2'deki tablo. Not: derinlik bildirim öncesi Fomo işlemlerinin fiyat etkisinden tahmin (kaba); 5x anında
  havuz bir miktar daha derin olabilir, ama büyüklük sırası değişmez.

### 6. Önerilen yol

**Adım 1 — Gerçeklik testi (1-2 hafta, önce bu).** `/canli` açılır; sabit küçük tutarla (ör. $20-25) yetişebildiğiniz her
bildirimde işlem yaparsınız, satışta botun "5x oldu / süre doldu" mesajına uyarsınız. Cüzdanınızın **açık adresini**
(gizli anahtar değil) verirseniz gerçek alış/satışlarınızı zincirden okuyup simülasyonla yan yana koyarım: tepki süresi,
gerçek masraf, yetişilen bildirim oranı, gerçek kâr. Beklenen maliyet: en kötü durumda birkaç on dolar.

**Adım 2 — Dürüst hedef ve karar kapısı.** "Haftada 2x" yerine dolar hedefi (ör. "işlem başı $50 ile haftada net +$X").
Gerçeklik testi simülasyonun belirgin altındaysa ya da bildirimlere yetişmek pratik değilse Robinhood'da elle işlem
stratejisi bırakılır; tutuyorsa tutar kademeli artırılır (tavan ~$100-250/işlem).

**Adım 3 — Havuzu büyüt: BNB'ye ilk bakış.** Elimizdeki 3-26 Ekim BNB verisiyle (yeni indirme yok) Robinhood'daki ilk
sorular: günde kaç yeni coin 5. alıcıya ulaşıyor, 2x / 5x oranı, havuz derinliği. Robinhood'dan büyük ve derinse aynı
yöntem oraya taşınır; değilse BNB toplayıcı da kapatılır.

**Adım 4 — İşletme.** Bota alarm: 30 dk Fomo işlemi görmezse Telegram'a "⚠️ veri gelmiyor". Haftalık görevin raporu
kısa ve bildirimle (telefon / e-posta) size ulaşsın.

**Adım 5 — Sadeleştir.** Holder modelini kaldır (haftalık eğitim ~yarıya iner); 15 dk kuralına karar ver (öneri: kaldır,
herkes 3 saat); yeniden eğitimi iki haftada bire indir ya da dondurulmuş modelle bir kez karşılaştır; `PROJE.md`'yi
kısalt (güncel durum + kararlar öne, tarihçe arşive).

Sıra önerisi: 4 (yarım günlük iş, her şeyin sigortası) → 1 ile aynı anda 3 → 2 → 5.

