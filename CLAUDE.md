# Proje notu (yeni sohbetler için — önce bunu oku)

Fomo uygulamasında (fomo.family) işlem gören Robinhood Chain coinlerini tarayan, güven taraması yapıp Telegram'dan
bildirim gönderen bot + yükselecek coinleri erken bulma araştırması. Proje özeti: **`PROJE.md`**, tarihçe: `docs/ARSIV.md`, bot anlatımı:
`README.md`, kod: `rhscanner/`, araştırma: `scripts/`.

## Kullanıcı ve çalışma şekli
- Tüm iletişim **Türkçe**, adım adım. Kullanıcı çoğunlukla telefondan yazıyor.
- Sunucu komutlarını her birini ayrı kod bloğunda ver (telefondan kopyalanacak).
- **Şirket bilgisayarı kullanılmaz.** Her şey Oracle Cloud Shell + sunucu üzerinden.
- Telegram token, seed phrase, private key, Fomo girişi **asla sohbete yazdırılmaz**. Token sadece sunucudaki
  `.env` içinde (commit edilmez).
- **Türkiye'den Robinhood erişimi yasak** (kullanıcı, 10 Ekim): işlem sadece **Fomo'da yayınlanan coinlerde** yapılabilir.
  Strateji evreni Fomo coinleriyle sınırlı; tüm-pazar verisi sadece bu coinler için sinyal olarak kullanılabilir.
- Sadece ücretsiz kaynaklar. Ücretli bir şey (ör. Twitter API) önce fiyatıyla birlikte sorulur.
- Kullanım limiti önemli: gereksiz canlı test / uzun keşif yapma; bir iş beklenmedik uzarsa dur ve sor.
- Kullanıcıdan bulabileceğin bilgiyi isteme (ör. coin adresleri: GeckoTerminal/DexScreener aramasıyla bul).
- Branch: `claude/fomo-coin-scanner-app-mhz9rk` = **asıl proje dalı** (sunucunun `install.sh`'ı bunu kurar). Oturum başka
  bir branch atarsa (`ccr-...` / `claude/...`) ikisine de push et (kullanıcı izin verdi), ikisi aynı kalsın. PR açma
  (kullanıcı istemedikçe). Diğer dallar (`PROJE.md` §7): `veri` = veri arşivi (kalmalı), `main` = GitHub'ın boş ilk
  dalı (kullanılmıyor), eski oturum dalları = asıl dalda olmayan bir şey içermeyen kopyalar (kullanıcı "kalsın" dedi).
  Yeni oturumda dal sorulursa bunu açıkla.
- **Push'tan önce testler mutlaka geçmeli** (`python -m pytest -q`; komut zincirinde sonucu kontrol et).
- Telegram mesajları HTML: metinde çıplak `<` olursa Telegram mesajı reddeder ve komut sessizce cevapsız kalır
  → `escape()` / `&lt;` kullan; `tests/test_telegram_html.py` bütün rapor biçimlerini bu yüzden kontrol ediyor.

- **İş atlanmaz (kullanıcı kuralı, 3 Ekim):** konuşulan her iş `PROJE.md` §0 "Açık işler" listesine yazılır;
  listedeki işler bitmeden yeni işe geçilmez. Kullanıcı "şimdilik geç" derse "ertelendi" olarak kalır ve **her adım
  sonunda / uygun anda hatırlatılır**. Yeni oturumda önce §0'a bak. Kullanıcıyla her zaman Türkçe konuş.

## Çalışma biçimi (Opus 5.6, 22 Aralık 2026)
Kaynak: claude.dev "Getting the most out of Opus 5.6" (21 Aralık 2026), bu projeye uyarlandı. Çelişki olursa bu dosyadaki
proje kuralları ve kullanıcının son mesajı önceliklidir.

- **Başlarken:** planı bir iki cümleyle söyle. Sonra sadece büyük bir bölüme geçince, plan değişince ya da uzun süren bir
  iş başlatınca kısa haber ver.
- **Hedefi ölçütle al:** yöntem sınavında ölçüt `scripts/scorecard.py` (`PROJE.md`, "Test ölçütü"). Adımları kendin seç; ölçütü değiştirme.
- **Kod testi:** çalışırken değiştirdiğin kısmın testini bir kez, push'tan önce tüm testleri bir kez çalıştır.
  Geçen testi tekrar çalıştırma. Zor tekrarlanan hata, veri taşıma ya da emir/para hesabı gibi riskli işte gerektiği
  kadar kontrol et.
- **Araştırma ölçümü bu sınırın dışında:** strateji sınavı, eski ↔ yeni karşılaştırması ve sızıntı kontrolü kısaltılmaz.
- **Sadece isteneni yap.** Başka iş görürsen sonda listele, dokunma. Konuşulan iş yine
  `PROJE.md` §0'a yazılır.
- **Değişiklik isteğinde** belirtilmeyen her şey aynı kalır; geçme listesi de değişmez.
- **Bağımsız düşün:** başka ajanın ya da eski devir notunun dediğini kanıtla karşılaştır, körü körüne uyma. Kullanıcının
  kararı ve buradaki kurallar bunun dışında: onlara uyulur.
- **Önemli bulguyu son cevaba yaz;** kullanıcı ara çıktıları görmez.
- **İkinci göz:** büyük bir bulguyu kesinleştirmeden önce hatasını arayan ayrı bir inceleme yap, en fazla iki tur. Sonda
  hâlâ zayıf olanı söyle.
- **Efor:** orta (varsayılan) ile başla; kolay kontrol edilen işte düşük yeter.

## Proje durumu → `PROJE.md`
**Yeni sohbette ilk iş: `PROJE.md`'yi oku** (amaç, test ölçütü, nerede duruyoruz, §0 açık işler, geçerli bulgular). Tek güncel özet
odur; durum burada tekrarlanmaz. Geçmiş sonuçların hangisinin geçerli olduğu: **`DENETIM.md`** (23 Aralık geriye dönük denetim). Eski ayrıntılar `docs/ARSIV.md`'de, aynı § numaralarıyla: **baştan sona okuma**, gereken bölümü
`grep` ile bulup sadece onu oku. Çelişki olursa `PROJE.md` geçerli.
- **Amaç (kullanıcı, 10 Kasım):** kârlı yöntemi testle bulmak (`scripts/scorecard.py`); bot ve canlı ikincil. Gerçek parayla deneme
  önerilmez. Bot 28 Aralık'ta kullanıcı isteğiyle karneyle eşitlendi (`PROJE.md` §4.16i); bunun dışında yeni bot özelliği yapılmaz.
- **Kapsam:** sadece Robinhood Chain'deki Fomo coinleri. pump.fun ve BNB **bırakıldı** (10-11 Kasım), Base ertelendi.
- Alım-satım kararı kullanıcının; bot işlem yapmaz.
- Adım adım ilerlenir, her adım sonunda kullanıcıyla durulur ve ertelenen işler (§0) hatırlatılır.
- Önemli bulgu/karar sonrası `PROJE.md` güncellenir ve **kısa tutulur**: eskiyen ayrıntı `docs/ARSIV.md`'ye taşınır.

## Araştırmada uyulacak ölçüm kuralları (her biri bir kez sahte sonuç üretti; ayrıntı `PROJE.md` §6)
Gelecek bilgisi yok · bildirim fiyatı o anda bilinen son alım fiyatı (gelecekteki işleme bağlanmaz; son 3 alımın ortancası 2x'i şişirir) · "ileride Fomo'ya gelen
coinler" gibi evren seçimi yok · 2x iki ardışık alımla, coin başı tavan 100x · düşüş/son değer tüm işlemlerden, ölü coin
yarı fiyat · yol sırası · süresiz 2x'te veri sonunda yeterince izlenmeyen coin "olmadı" sayılmaz · kayan pencere, gün
gün, "en iyi %1 hariç" kontrolü · boş/dolu veri gelecekteki bir koşula bağlı olmasın (arz sadece "20+ işlemli" coinlerde = sızıntı) · 2x seçim ölçüsü brüt, yöntem sınavı (`scorecard.py`) masraflar dahil · **satılabilirlik:** her seçim alışta ve satışta satış simülasyonundan geçer (`--sellable`); satılamayan coinin 2x/5x'i kâr değil, sınav botun elediğini eler (22 Aralık'a kadar bu yoktu, geçmiş kârın ~%80'i sahteydi, `DENETIM.md`) · çıkış fiyatı havuzun kendi fiyatından · büyük sonuç başka kodla bağımsız tekrar hesaplanmadan kesinleşmez · aynı girdi aynı sonuç (kararlı sıralama, arz ilk alım bloğundan ve saklı; tek tohumun hafta sonucu ±$1-2 bin oynar → karnenin modeli 10 tohumun ortalaması, `PROJE.md` §4.16h). Sonuç fazla iyiyse
önce hata ara.

## Sunucu
- Oracle Always Free, VM.Standard.E2.1.Micro, Ubuntu 24.04, IP `79.76.124.29`, kullanıcı `ubuntu`.
- Cloud Shell'den bağlantı: `ssh -i ~/.ssh/fomo ubuntu@79.76.124.29`
- Yapıştırma bozulmasın diye önce: `bind 'set enable-bracketed-paste off'`
- Güncelleme: `bash ~/Coin/deploy/install.sh` (systemd servisi `rhscanner`, DB `~/Coin/rhscanner.db`)
- Eski ikinci servis `fomosol` (pump.fun/Solana toplayıcı) **10 Kasım'da kapatıldı** (kullanıcı: pump.fun bırakıldı, veri dalı
  doluyordu); `install.sh` onu durdurup siler, `~/Coin/solana.db` diskte kalır; `veri` dalında `solana/` 27 Ekim'e kadar.
  Gece 00:20 UTC `fomosol-export.timer` (adı eski) Robinhood günlerini `veri` dalına gönderir (`.env`: `VERI_GITHUB_TOKEN`; 29 Aralık'ta
  yenilendi, bitiş tarihi kayıtlı değil; dolarsa gece gönderimi durur, `veri` dalında yeni `robinhood/<gün>/` gelmez).
- BNB toplayıcı `fombnb` (`rhscanner/bnb.py` → `~/Coin/bnb.db`) **11 Kasım'da kapatıldı** (kullanıcı: BNB araştırmadan
  çıktı, `PROJE.md` §4.17); `install.sh` onu durdurup siler. `veri` dalında `bnb/` ve `arastirma/bnb-geri/` duruyor.
- Bot gördüğü her Robinhood Fomo işlemini `fomo_log`'a yazar; gece gönderimi `robinhood/<gün>/` (araştırmada
  `solana_import.py --chain robinhood`). Haftalık görev (Perşembe) `scripts/weekly_exam.sh` ile standart sınavı yapar (`PROJE.md` §4.16c); aynı görev botun modelini de `veri` dalına koyar, bot 6 saatte bir bakıp kendisi yükler (`model_update.py`, `PROJE.md` §4.16i).
- Log: `journalctl -u rhscanner -n 50 --no-pager`; hata arama:
  `journalctl -u rhscanner --since "90 min ago" --no-pager | grep -i -E "traceback|error" | tail -25`
- Tek seferlik iş sunucuda: `cd ~/Coin && .venv/bin/python -m rhscanner <komut>` (bot da aynı RPC'yi kullanır;
  RPC'yi yoğun kullanan işlerde botu `sudo systemctl stop rhscanner` ile durdur, sonra `start`).

## Zincir gerçekleri
- Robinhood Chain: chain id 4663, Arbitrum Orbit, ~10 blok/sn.
- Public RPC `https://rpc.mainnet.chain.robinhood.com`: `eth_getLogs` sıkı rate-limit (429), 10k log sınırı,
  eski aralıklarda "log query timed out". Yedek: dRPC `https://robinhood.drpc.org`.
- Blockscout sunucudan Cloudflare 403 veriyor → holder'lar RPC Transfer loglarından hesaplanıyor.
- Fomo emir akışı: entry `0xccc88a9d...`, executor `0xb92fe925...`; **26 Ekim ~14:00 UTC'den beri ikinci çift**
  entry `0x5567954c...`, executor `0x0729e2a4...` (aynı olay; BNB'de de aynı adresler); **30 Aralık ~22:00 UTC'den beri
  üçüncü çift** entry `0x6c25a785...`, executor `0xf07fdbfe...` (alımların ~yarısı, satış yok) — `fomo.py` `FOMO_CONTRACTS` hepsini okur (`docs/ARSIV.md` §0 B7). Her işlemde işlem yapan cüzdan ve USDG tutarı görünür. Gece arşivindeki günlük işlem sayısı
  birden düşerse önce Fomo'nun kontrat değiştirip değiştirmediğine bak.
- Pons V2 factory `0x7ed598bc...`, lansman olayı: topic1=token, topic2=curve, topic3=launcher
  (`checks/deployer.py`). Günde ~6-7 bin lansman; `launches.py` hepsini (curve adresiyle) SQLite'ta indeksliyor.
- Pons coini mezuniyete kadar kendi curve kontratında işlem görür: `CurveBuy`/`CurveSell` (topic2=alıcı/satıcı;
  data: eth, token, ücret, vergi — `pons.py`). DexScreener mezuniyet öncesini göstermez.
- Mezun olan coin **yeni bir havuzda yeni hayata başlar** → yaş = lansman ile havuz yaşından genç olanı.
- DexScreener yeni coinleri geç listeler → başlangıç fiyatı yedeği: son Fomo işlemi (USDG ÷ miktar).
- GeckoTerminal (ücretsiz, ağ adı `robinhood`): trend/işlek havuzlar, saatlik OHLCV; ~30 çağrı/dk sınırı, yavaş.
- Uniswap V4 PoolManager, WETH, USDG adresleri `config.py`'de.

## Geliştirme
- Test: `python -m pytest -q` (dev bağımlılıkları `requirements-dev.txt`). Sistem Python'unda `cryptography`
  bozuksa temiz venv kur (`python -m venv ...; pip install -r requirements-dev.txt`). 168 test.
- CLI: `python -m rhscanner check <adres>`, `trend`.
- Kontratlar: `contracts/`, derleme `scripts/compile_contracts.mjs` (solc 0.8.26, viaIR).

## Mimari (dosyalar)
`bot.py` Telegram + akış (Fomo'da 10 dk'da `/minalici` alıcı ve `/minhacim` $ → güven taraması → skor ≥ `/minskor`
ise bildirim) · `fomo.py` Fomo işlemleri · `analyzer.py`/`checks/`/`scoring.py` güven skoru (Fomo churn = sahte
hacim bulgusu, bot'un tracker'ından `fomo["churn_share_30m"]` ile) · `launches.py` Pons lansman indeksi
(geliştirici geçmişi) · `paper.py` + `paper_model.json` + `paper_book.json` kâğıt test (5. alıcıda
puan, en iyi %5'e (9 Ekim'e kadar %2) sanal işlem + yanında "5x'te hepsini sat" kuralı (`paper_trade_5x`, 3 sa sonra likidite çekilmişse 0) ve yan kural "5x'te yarısı, kalanı 10 dk sonra" (`paper_trade_10`, sütunlar `*10`), `/karne`; tablolar `paper_log`, `paper_book`, `paper_pending`, `scan_known`; model
`scripts/paper_export.py` ile; ikinci model + holder kriterleri `paper_model_h.json` / tablo `paper_log_h`,
`paper_export.py --holder`; bu ölçü şişik, `/karne eskiolcu`) · **karne ölçüsü (28 Aralık):** `exam.py` = `scripts/`teki sınavın numpy'siz kopyası (**scorecard / pool_depth / sell_check / lp_control / v4_chain değişirse burası da değişir**, `tests/test_exam.py` ikisini karşılaştırır), `picks.py` seçimler + yöntemler + frenler (tablo `exam_picks`), `chainwatch.py` zincir geneli rug oranı (`chain_pools`), `model_update.py` haftalık model · `live.py` gerçek bildirim (`/canli`, kapalı; satılamama elemesi V4SellProbe ile,
güven puanı `trust_model.json`; 11 Kasım'dan beri sadece **Pons dışı** seçimler bildirilir ve takip **yan kuralla**: 5x'te
"yarısını sat", 10 dk sonra "kalanını sat", 3 saatte 5x yoksa "süre doldu"; 15 dk riskli kuralı kaldırıldı, `PROJE.md` §4.16d —
ve likidite takibi; tablo `live_log`) · `hooks.py` V4 hook kaydı · `report.py` güven raporu metni · `solana.py` Fomo Solana işlem toplayıcı (pump.fun curve + PumpSwap, websocket) · `bnb.py` Fomo BNB toplayıcı · `watchdog.py` kör bot alarmı (30 dk işlem yok / işlem sayısı birden düştü → Telegram) · `flow.py` akış özellikleri
(araştırma; ileride canlı kural). Sunucudaki DB'de eski `signals` tablosu duruyor, artık yazılmıyor/okunmuyor.
Araştırma betikleri `scripts/` — kullanılanlar `PROJE.md` §7'de, eskiler `docs/ARSIV.md` §7'de.

## Telegram komutları (hepsi bot.py HELP'te)
`/check <adres>` `/trend` `/minskor` `/minalici` `/minhacim` `/durdur` `/devam` `/durum` `/karne [yöntem]` `/yontem [ad]` `/model [yukle]` `/kagitbildirim ac|kapat` `/canli ac|kapat`

## Veri (araştırma)
**Veri arşivi: GitHub `veri` dalı** (~3,7 GB; içerik `docs/VERI.md`): kökte gün başına parquet 1 Eylül – 10 Kasım, sonrası
`robinhood/<gün>/` (botun gece gönderimi), `supply.parquet`, `arastirma/`. **Tamamını çekme** (düz `git fetch origin veri` takılıyor):
kısmi klon ve fomo.db kurulumu `PROJE.md` "Araştırma ortamını kurmak"; en kolayı `bash scripts/weekly_exam.sh`.
Botun kaçırdığı gün: `robinhood_fill.py <veri> <gün>` + commit/push; **köke yeni parquet koyma** (`solana_import` kökteki son bloktan
önceki `robinhood/` günlerini atlar, `PROJE.md` §7). RPC'ye `user-agent` başlığı gerekir.
Fomo olaylarında satış $'ı yok → USDG Transfer(to=executor) ile eşleniyor; Fomo toplu tx'lerinde
~%5 satış fiyatı bozuk → yükseliş için ALIM'ları kullan (düşüş için tüm işlemler, `PROJE.md` §6). Araştırma venv'i: `numpy pandas pyarrow scikit-learn`.

