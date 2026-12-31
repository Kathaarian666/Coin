# Geriye dönük denetim (23 Aralık 2026)

Kapsam: 10 Eylül – 16 Aralık'ın bütün sınav sonuçları ve kararları; `PROJE.md`, `docs/ARSIV.md`, haftalık karneler (`veri` dalı
`arastirma/haftalik/`), 22 Aralık bağımsız kontrolü (`/mnt/project-files/dogrulama/`). Soru: hangi sonuç hâlâ geçerli, hangisi
hatalı girdiyle ölçüldü, hangisi hiç yeniden ölçülmedi. Önceki denetim (10 Kasım) `docs/ARSIV.md` sonunda.

**Yöntem.** 17 Aralık karnesinin seçimleri (862, Pons dışı 367) aynen kullanıldı. Önce yayınlanan karne 22 Aralık düzeltmesinden
önceki kodla (`a785ba1`) **birebir** tekrar üretildi, sonra iki düzeltme ayrı ayrı uygulandı: (1) 3 saat çıkış fiyatı havuzdan,
(2) satış kontrolü: V4 seçimleri botun satış simülasyonuyla (22 Aralık, `sellable_top15.parquet`), V2/V3/havuzu bilinmeyen 63 Pons
dışı seçim yeni bir transfer testiyle (alışta ve satışta; botun simülasyonuyla 14/14 aynı sonucu veriyor), Pons coinleri satılabilir
(şablonu satışı engelleyemez, bot da böyle sayıyor). Ölçüt aynı (`scorecard.py`: $1.000 kasa, $100, 10 sn, ölçülen derinlik + ücret).
Betikler, karneler, seçim başı bayraklar: `/mnt/project-files/denetim/`.

## 1. Kısa hüküm

- **Ana yöntemin yayınlanan geçmiş kârının ~%80'i satılamayan coinlerden geliyordu.** Ana yöntem (Pons dışı + yan kural), 14 hafta, sınırsız
  kasa: **+$44.370 → +$8.790**; Fomo'da hiç kimsenin satmadığı kazananlar da sayılmazsa **+$2.018**. Eski yöntem (hepsi, 5x'te
  sat): +$34.044 → +$15.560.
- **Gerçek (satılabilir) kâr tek bir dönemde var: 24 Eylül – 28 Ekim** (5 hafta, kasa kuralıyla +$12.167). İlk iki hafta
  (10-23 Eylül) zararda (−$1.517; yayınlanan +$26.985). **29 Ekim'den beri 7 haftada −$910**; hiçbir hafta +$135'i geçmiyor.
- Kasa kuralıyla ana yöntem **5/13** tam haftayı geçiyor (yayınlanan 7/14). Kötümser koşulda da 5/13.
- **Model satılamayan coinlere yöneliyor.** Pons dışı seçimlerin alışta satılamaz olanı Eylül %23, Ekim %21, Kasım %75, Aralık
  %43; aynı aylarda 5. alıcıya ulaşan bütün Pons dışı coinlerde "Fomo'da hiç satılmamış" oranı %9, %17, %24, %41. Sebep etiket:
  2x/5x iki ardışık **alımla** ölçülüyor, satılamayan coinde fiyat sadece alımla yükselir. Pons dışı 5x'lerin %20-55'i 5x'ten sonra
  Fomo'da hiç satılmamış (Pons'ta 0).
- **11 Kasım "sadece Pons dışı" kararının dayanağı büyük ölçüde sahteydi:** işlem başı Pons dışı +$63 ↔ Pons +$22 (5x kuralı),
  düzeltilince **+$23 ↔ +$19**. Yan kuralla +$34 ↔ +$17. Fark var ama küçük; 29 Ekim'den beri bütün seçimler (−$369) ana yöntemden
  (−$911) az kaybediyor (yan kural, sınırsız kasa).
- **Pazarın küçülmesi gerçek:** satılabilen (5x'ten sonra Fomo'da satışı olan) 5x coin haftada 538'den 1-8'e indi. Aralık'ın V2/V3
  zararları da gerçek rug (63 V2/V3 seçimin hepsi satılabilir çıktı).
- **Ölçüm gürültüsü büyük:** kod değişmeden aynı geçmiş hafta karneden karneye ince haftalarda $60-400 oynuyor (§4; nedeni 25 Aralık'ta bulunup düzeltildi, `PROJE.md` §4.16h).
  Kasım-Aralık'taki haftalık farkların çoğu bu gürültünün içinde.
- **Bugün gerçek kâr gösteren bir yöntem yok.** Adaylar 24 Aralık'tan itibaren düzeltilmiş sınavla ileri haftada izleniyor.

## 2. Düzeltilmiş haftalık karne

**Not (31 Aralık):** bu tablo 23 Aralık'taki tek tohumlu modelin seçimleriyle. Güncel haftalık tablo (10 tohumlu model, aynı düzeltmeler)
`PROJE.md` §4.16c'de (16 haftada 3 geçen hafta); tek tek haftalar oynadı ama hüküm aynı: gerçek kâr Eylül sonu – Ekim, 29 Ekim'den beri zarar.

Ana yöntem = Pons dışı + yan kural; eski yöntem = bütün seçimler, 5x'te hepsini sat. Kasa kuralıyla ($1.000/hafta), "ihtiyatlı"
hariç (o sınırsız kasayla: zincirde satılabilir görünüp Fomo'da hiç kimsenin satmadığı kazananların kârı 0 sayıldı).

| Hafta | Pons dışı seçim | alışta satılamaz | Yayınlanan ana | **Düzeltilmiş ana** | kötümser | ihtiyatlı | Eski yöntem yayınlanan | Eski yöntem düzeltilmiş |
|---|---|---|---|---|---|---|---|---|
| 10 Eyl | 72 | 12 | +9.004 | **−913**¹ | −905 | −1.863 | +9.243 | +2.662 |
| 17 Eyl | 65 | 24 | +17.981 | **−604** | −896 | −604 | +6.454 | −925¹ |
| 24 Eyl | 38 | 5 | +3.293 | **+867** | +823 | +867 | +4.590 | +2.968 |
| 1 Eki | 35 | 1 | +4.114 | **+4.100** | +3.567 | +176 | +5.190 | +5.018 |
| 8 Eki | 32 | 1 | +4.349 | **+4.421** | +4.009 | +1.573 | +3.105 | +3.082 |
| 15 Eki | 39 | 11 | +4.278 | **+2.063** | +1.652 | +2.063 | +3.598 | +1.755 |
| 22 Eki | 14 | 6 | +468 | **+716** | +708 | +716 | +25 | +204 |
| 29 Eki | 16 | 12 | +1.552 | **−169** | −172 | −169 | +1.096 | −185 |
| 5 Kas | 10 | 5 | −443 | **+40** | −57 | +40 | −441 | +1 |
| 12 Kas | 6 | 6 | +249 | **0** (işlem yok) | 0 | 0 | +569 | −218 |
| 19 Kas | 9 | 8 | +76 | **−48** | −41 | −48 | +967 | +606 |
| 26 Kas | 11 | 9 | +439 | **+135** | +123 | +135 | +729 | +438 |
| 3 Ara | 9 | 6 | −306 | **−232** | −239 | −232 | −306 | −232 |
| 10 Ara | 11 | 2 | −684 | **−636** | −659 | −636 | −773 | −730 |
| **Geçen hafta** | | | 7/14 | **5/13**² | 5/13 | | 10/14 | 6/14 |

¹ Kasa ilk günlerin kayıplarıyla bitiyor (10 Eyl: 60 seçimin 13'ünde işlem); sınırsız kasayla ana −1.863, eski −327.
² 12 Kas haftasında ana yöntemde işlem yok (6 seçimin 6'sı alışta satılamaz), sayılmadı.

- 3 saat çıkış düzeltmesi tek başına küçük (ana 14 haftada +$44.371 → +$43.943, sınırsız kasa); farkın neredeyse tamamı satış kontrolünden.
- Satılamaz çıkan 115 ana yöntem seçiminin (108'i alışta, 7'si sonradan) 105'inde alıştan sonra **tek bir Fomo satışı yok**; en çok
  "kazandıran" 10 seçimin 9'unda hiç satıcı yok. Yani bu coinler Fomo'dan alanlar için gerçekten satılamazdı.
- **Belirsiz kalan:** Ekim'de zincirde satılabilir görünen ama Fomo'da kimsenin satmadığı 14 isabet (+$6.800). Havuzlarında 3 saatte
  yüzlerce satış var ama hepsi 1-2 göndericiden (aynı yönlendirici ya da yaratıcının botu); gerçekte satılabilir miydi bilinmiyor.
  "İhtiyatlı" sütunu bunları 0 sayıyor.
- "V2'siz" aday (17 Ara): düzeltilmiş hesapta 29 Ekim'den beri −$167 (ana −$910). Zararı azaltıyor, kâra çevirmiyor.

## 3. Sonuç defteri

"Şişik" = satılamayan coinler satılmış sayılarak ölçüldü (22 Aralık'a kadarki bütün kâr rakamları). "Geçerli" = bu hatalardan etkilenmiyor
ya da düzeltilmiş ölçümle aynı sonuç.

| § | Bulgu (o zamanki) | Durum | Not |
|---|---|---|---|
| 4.1 | Tuzak oranı %3,6 (Pons dışı %7,6) | Geçerli, ama seçimleri anlatmıyor | Bütün coinlerde, Eylül. Seçimlerde satılamaz oranı %21-75 |
| 4.2 | 2x'e medyan 17 dk; hızlı, büyük alımlı coin iyi | Büyük ölçüde geçerli | Evren Pons ağırlıklı (Pons'ta satılamaz yok); Pons dışı 5x'lerin %20-55'i 5x'ten sonra hiç satılmamış |
| 4.3 | En iyi %2'de 2x %55 | Şişik | Satılamayanlar dahil; ne kadar şişik olduğu ölçülmedi |
| 4.4b | Son Fomo fiyatından satma sahte kâr | Zaten düzeltilmişti | — |
| 4.4c | "5x'te hepsini sat" en iyi; haftada ~3,15x | Kural sırası muhtemelen geçerli, çarpanlar şişik | Yerini düzeltilmiş karne aldı |
| 4.4c, 4.8 | Tuzak/riskli seçimi elemek kârı düşürüyor; "kâr pompala-çek coinlerden" | **Geçersiz yorum** | Düşen kâr büyük ölçüde satılamayan coinlerin sahte kârıydı |
| 4.7, 4.12-4.15 | Kâğıt test ve haftalık final sınavları (kasa 1,57 → 1,92 → 1,37 → 0,91 → 1,31x) | Şişik | Satış kontrolü yok. Botun `/karne`'si de aynıydı (`paper.py`; 28 Aralık'tan karnenin ölçüsünde, `PROJE.md` §4.16i) |
| 4.10 | Yan kural (5x'te yarısı, kalanı 10 dk) | Geçerli | Düzeltilmiş: ana yan kural +$8.788 ↔ 5x'te hepsi +$6.059 |
| 4.11 | 5x'i Fomo'dan izlemek yeterli | Geçerli | Zamanlama, satılabilirlikten bağımsız |
| 4.16, 4.16b | 8 tam haftanın 7'si geçti | Şişik | Düzeltilmiş ana 5/13, eski 6/14 |
| 4.16b | Gerçek derinlik tahminin 3,75 katı; ücret ölçümü | Geçerli | Ölçüm yöntemi |
| 4.16c | Haftalık tablo | Düzeltildi | §2 |
| 4.16d | Sadece Pons dışı (ana yöntem) | **Dayanağı zayıfladı** | İşlem başı fark +$41 → +$4 (5x); 29 Eki'den beri bütün seçimler daha az kaybediyor |
| 4.16d | 15 dk riskli kuralı zararlı; %10 pay kararsız | Yeniden ölçülmedi | Karar (15 dk kuralı kaldırıldı, %10 pay ertelendi) değişmez |
| 4.16e | Pazar küçüldü; 3 Ara'dan beri V2 rug dalgası; iki ölçüm düzeltmesi | Geçerli | Satılabilen 5x'ler de aynı oranda düştü; V2/V3 seçimleri satılabilir, zarar rug'dan |
| 4.16f | Adaylar, frenler, "14 hafta zararsız" (düzeltme öncesi) | **Geçersiz** | Düzeltilmiş rakamlar §4.16f sonunda (22 Ara akşam): hiçbir aday zararsız değil |
| 4.16f | Zarar anatomisi, stop-loss, 276 kural, rug modeli, sağlamlık olasılıkları, para yönetimi, ETH freni | Şişik veriyle, yeniden ölçülmedi | Bunlara dayanarak karar verilmemeli |
| 4.16f | Yeniden eğitim karşılaştırması | **Yeniden ölçüldü (31 Aralık, `PROJE.md` §4.16l)** | Düzeltilmiş sınavda "5x etiketi + ağırlık" ana yöntemde belirgin iyi (geriye bakarak) |
| 4.17 | BNB bırakıldı | Karar geçerli | O sınavda da satış kontrolü yoktu; düzeltme sonucu ancak kötüleştirir |
| Denetim 10 Kas | "Elimizde gerçek bir sinyal var" | Kısmen | Satılabilir coinlerde sinyal sadece Eylül sonu – Ekim'de görünüyor |

## 4. Ölçüm gürültüsü: aynı hafta, farklı karne

Ana yöntem (yan kural) haftalık net, aynı geçmiş hafta yedi Perşembe karnesinde (12 Kasım – 17 Aralık sabahı; 17 Aralık düzeltmesi
hariç, satış kontrolü yok):

| Hafta | En düşük | En yüksek | Oynama |
|---|---|---|---|
| 10 Eyl | +7.947 | +9.365 | 1.418 |
| 22 Eki | −155 | +246 | 401 |
| 5 Kas | −418 | −181 | 237 |
| 12 Kas | +121 | +249 | 128 |
| 19 Kas | −44 | +163 | 207 |
| 26 Kas | +295 | +471 | 176 |
| 3 Ara | −467 | −404 | 63 |

Seçimler karneden karneye birkaç coin değişiyordu (nedeni 25 Aralık'ta bulunup düzeltildi, model 10 tohumun ortalaması oldu: `PROJE.md` §4.16h). Haftada 5-15 seçimle tek
bir coin sonucu $300-600 kaydırabiliyor (22 Eki: 7,7x yapan bir coin seçimden düşünce +398 → −155). **Kasım-Aralık'ta $200-300'lük farklarla verilen kararlar bu gürültünün içinde.**

## 5. Ölçüm hataları kronolojisi

| Tarih | Hata | Etkisi |
|---|---|---|
| 2 Eki | Bildirim fiyatı son 3 alımın medyanı | 2x oranı şişik (%28,5 → %25,9) |
| 2 Eki | Arz sadece 20+ işlemli coinlerde | Modele gelecek bilgisi |
| 4 Eki | Sessiz coini son Fomo fiyatından satma | Sahte kâr (gerçek değer: çekilen likidite = 0) |
| 11 Kas | Çıkışta satış ücreti düşülmüyordu; derinlik tahmini kaba | Küçük; iki yönde |
| 12 Kas | "Geçmiş haftaların seçimleri değişmez" varsayımı tutmadı | Gürültü (§4); nedeni 25 Aralık'ta bulundu (aşağıda) |
| 17 Ara | Yan havuzdaki tek işlem pozisyonu sıfırlıyordu; V2/V3 havuzları okunmuyordu | Bazı haftalar ±$300 |
| 22 Ara | Zincir freninde küçük gelecek bilgisi | Sonuç değişmedi |
| 22 Ara | **Satılamayan coinler satılmış sayılıyordu**; 3 saat çıkış fiyatı son Fomo fiyatlarından | Ana yöntemin geçmiş kârının ~%80'i (§1) |
| 25 Ara | Kararsız sıralama, her karnede "şimdiki" arz (gelecek bilgisi), kayan lansman zamanı; tek tohumlu model | Aynı geçmiş günün seçimlerinin %6-12'si değişiyordu; düzeltildi, 28 Aralık'tan model 10 tohumun ortalaması (`PROJE.md` §4.16h) |

**Neden 2,5 ay fark edilmedi:**
- Sınav canlı botla aynı kuralı uygulamıyordu: botun gerçek bildirimi 3 Ekim'den beri satılamayan coini eliyor (`live.py` `sell_gate`;
  `/canli` kapalı olduğu için hiç çalışmadı), sınav ve kâğıt test bu kontrolü hiç yapmadı. "Sınav = bot" karşılaştırması yapılmadı.
- İşaret erken vardı: 2 Ekim'de "satılamayan coinin 2x'i anlamsız" yazıldı (§4.1); 4 ve 9 Ekim'de "tuzak elemek kârı düşürüyor"
  bulundu ama kârın tuzaklardan geldiği sorgulanmadı.
- Her bulgu aynı sınav koduyla "doğrulandı". İlk bağımsız kontrol 22 Aralık'ta yapıldı ve bu hatayı ilk seferde buldu.
- Aynı verilere bakılarak ~300 kural ve 20 fren ayarı denendi; şişik veride "zararsız" kural bulmak kolaydı.
- Küçük tutarla gerçek işlem yapılmadığı için (10 Kasım denetiminin 1. önerisi; kullanıcı kararı: gerçek para yok) hata simülasyon
  dışından da görülemedi.

## 6. 10 Kasım denetiminin önerileri

| Öneri | Durum |
|---|---|
| Bot alarmı | Yapıldı (11 Kasım, `watchdog.py`) |
| BNB'ye bakış | Yapıldı, bırakıldı (11 Kasım) |
| Sadeleştirme (holder modeli, haftalık eğitim, 15 dk kuralı, kısa PROJE.md) | Yapıldı |
| Dolar cinsinden hedef | Yapıldı (+$500/hafta); "bu pazarda gerçekçi mi" açık (§0) |
| Küçük parayla gerçeklik testi | Yapılmadı (kullanıcı kararı) |
| Depoyu gizli yapmak | Karar bekliyor |

## 7. Açık kalanlar

1. ~~Karne V2/V3/havuzu bilinmeyen seçimlerde satış kontrolü yapmıyor~~ **yapıldı (23 Aralık):** `sell_check.py` bu seçimlere
   transfer testi uyguluyor, karne 24 Aralık'tan ana yöntemin bütün Pons dışı seçimlerini kontrol ediyor (`sellable_top5.parquet`).
   Gerçek veride bu denetimin sonucuyla 367/367 aynı.
2. ~~Model etiketi satılamayan coinleri kazanan sayıyor~~ **denendi (23 Aralık, `PROJE.md` §4.16g):** "2x ve satılabilir" etiketi
   honeypot seçimini azalttı ama satılabilir kazananı artırmadı; düzeltilmiş sınavda daha kötü, model değişmedi.
3. Zincirde satılabilir görünüp Fomo'da kimsenin satmadığı coinler (§2): gerçekte satılabilir miydi.
4. ~~Botun `/karne`'si (`paper.py`) satış kontrolü yapmıyor~~ **düzeltildi (28 Aralık, `PROJE.md` §4.16i):** `/karne` artık karnenin
   ölçüsüyle (`exam.py`, `picks.py`); eski şişik görünüm `/karne eskiolcu`. Sunucuya 29 Aralık'ta kuruldu.
5. ~~Karneden karneye kayma (§4)~~ **çözüldü (25 Aralık, `PROJE.md` §4.16h):** 3 hata (kararsız sıralama, "şimdiki" arz, kayan
   lansman zamanı) düzeltildi. Tek tohuma bağlılık için kullanıcı 28 Aralık'ta 10 tohumun ortalamasını seçti: karnede 31 Aralık'tan,
   botta 29 Aralık kurulumundan.
6. 22 Aralık öncesi §4.16f analizleri düzeltilmiş veriyle tekrarlanmadı. Hangilerinin tekrarlanmaya değer olduğu: `PROJE.md` §4.16k (31 Aralık).
7. ~~17-21 Aralık ana yöntem~~ **ölçüldü:** 24 Aralık karnesinde 17 Ara haftası +$341, kaldı (31 Aralık karnesinde yeni modelle +$298;
   `PROJE.md` §4.16c).

## 8. Dosyalar (`/mnt/project-files/denetim/`)

- `karneler/k_main_old.txt` (yayınlanan, eski kod) · `k_main_exit.txt` (sadece 3 saat düzeltmesi) · `k_main_fix.txt` (iki düzeltme) ·
  `k_main_fix_pess.txt` · `k_main_strict.txt` · `k_main_nov2_fix.txt` · `k_all_*.txt` (eski yöntem) · `k_pons_fix.txt` ·
  `pazar_5x_satilabilir.txt` (haftalık 5x ve satılabilen 5x sayısı).
- `veri/main_flags.parquet` (ana yöntem seçimi başına satılabilirlik, Fomo satış sayısı, sonuç) · `sellable_all.parquet` (V4 + V2/V3
  satış kontrolü, `scorecard --sellable` biçiminde) · `sell_nonv4.parquet` · `label.parquet` (5. alıcıya ulaşan her coin: 2x/5x, sonra
  Fomo satışı var mı) · `d_*_fix.parquet` (seçim başı sonuç).
- `betikler/`: `runs.sh`, `runs2.sh` (karneler), `sell_nonv4.py`, `validate.py` (botun simülasyonuyla karşılaştırma), `label.py`,
  `drift.py`, `swapcount.py`, `table.py`.
