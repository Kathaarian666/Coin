#!/usr/bin/env bash
# Haftalık standart sınav (PROJE.md §4.16 / §4.16b, kullanıcı 11 Kasım: haftalık görev yeni ölçüte).
#
#   bash scripts/weekly_exam.sh [çalışma klasörü=/tmp/haftalik]
#
# Adımlar: araştırma venv'i → veri dalı (kısmi klon, /tmp/veri) → fomo.db (parquet arşivi + robinhood/ günleri, arz,
# Pons lansmanları) → veri sağlığı (son 14 günün günlük işlem sayısı) → winner_study → profit_study (5. alıcı, 2x
# modeli, walk-forward, en iyi %5) → botun modeli (paper_export --out, §4.16i) → scorecard --fetch (zincir olayları) → pool_depth (zincirden derinlik + ücret) →
# karne (başlık, kötümser, --dump; aday: en iyi %15, sadece V4, likidite kimde, §4.16f; satış kontrolü: §6 kural 11;
# aday model: 5x etiketi + 14 gün ağırlık, profit_study'nin x5w modeli, §4.16l; zincir verisi ana karneninkinden). Çıktılar <çalışma>/ altında; kalıcı olanlar veri dalında arastirma/haftalik/
# (her hafta üzerine yazılır: seçimler, zincir olayları, derinlik) ve arastirma/haftalik/karne_<gün>.txt.
# Zincir RPC'si gerekir (rpc.mainnet.chain.robinhood.com / robinhood.drpc.org). veri dalına push en sonda, ayrı:
#   PUSH=1 bash scripts/weekly_exam.sh
set -euo pipefail

REPO=$(cd "$(dirname "$0")/.." && pwd)
W=${1:-/tmp/haftalik}
VERI=${VERI:-/tmp/veri}
PY=${PY:-$W/venv/bin/python}
TODAY=$(date -u +%F)
mkdir -p "$W" /tmp/claude-0/data   # profit_study.py yazdığı yer sabit
cd "$W"
log() { echo; echo "=== $(date -u +%H:%M:%S) $*"; }

if [ ! -x "$PY" ]; then
  log "venv"
  python3 -m venv "$W/venv"
  "$W/venv/bin/pip" install -q -r "$REPO/requirements-dev.txt" numpy pandas pyarrow scikit-learn
fi

if [ ! -d "$VERI/.git" ] && [ ! -f "$VERI/.git" ]; then
  log "veri dalı (kısmi klon)"
  git -C "$REPO" fetch --depth 1 --filter=blob:none origin veri
  git -C "$REPO" worktree add --no-checkout "$VERI" FETCH_HEAD
  git -C "$VERI" sparse-checkout set --no-cone '/arastirma/haftalik/' '/arastirma/2026-11-1*/' '/*.parquet' '/robinhood/'
  git -C "$VERI" checkout -q
fi

if [ ! -f fomo.db ]; then
  log "fomo.db"
  "$PY" "$REPO/scripts/data_import.py" "$VERI" fomo.db
  "$PY" "$REPO/scripts/solana_import.py" "$VERI" fomo.db --chain robinhood
  "$PY" "$REPO/scripts/fomo_supply.py" fomo.db
  "$PY" "$REPO/scripts/pons_launches.py" fomo.db
fi

log "veri sağlığı: günlük Fomo işlemi (son 14 gün; birden düşüş = bot kör, CLAUDE.md 'Zincir gerçekleri')"
"$PY" - <<'EOF'
import sqlite3, pandas as pd
db = sqlite3.connect("fomo.db")
d = pd.read_sql("SELECT date(ts, 'unixepoch') AS gun, COUNT(*) AS islem FROM trades GROUP BY gun ORDER BY gun", db)
med = d.islem.iloc[-30:-1].median()
for r in d.iloc[-14:].itertuples():
    print(f"  {r.gun}: {r.islem:>7}" + ("   <-- DÜŞÜK (30 gün medyanının %20'sinden az)" if r.islem < 0.2 * med else ""))
EOF

if [ ! -f winners.parquet ]; then
  log "winner_study (RAM ~7 GB)"
  # 24 Aralık: 8 GB'lık oturumda bellek yetmedi (süreç öldürüldü); takas alanı yoksa aç (sonucu değiştirmez, ~5 dk yavaşlatır)
  if [ "$(id -u)" = 0 ] && [ "$(awk '/^SwapTotal/ {print $2}' /proc/meminfo)" = 0 ]; then
    { fallocate -l 12G "$W/swap" && chmod 600 "$W/swap" && mkswap "$W/swap" && swapon "$W/swap"; } > /dev/null || echo "  (takas alanı açılamadı)"
  fi
  "$PY" "$REPO/scripts/winner_study.py" fomo.db winners.parquet 2026-09-03 "$TODAY"
fi

if [ ! -f picks_top5.parquet ]; then
  log "profit_study (walk-forward, 10 Eylül'den)"
  "$PY" "$REPO/scripts/profit_study.py" fomo.db winners.parquet 2026-09-10 5 | tee profit_study.txt
  cp /tmp/claude-0/data/profit_k5_2x_0.05.parquet picks_top5.parquet
  rm -f picks_x5w.parquet  # yeni eğitimle birlikte yenilensin (veri doldurulup sınav yeniden çalışınca eskisi kalmasın)
fi
if [ ! -f picks_top15.parquet ]; then  # aday (PROJE.md §4.16f): en iyi %15, sadece Pons dışı (zincir işi az olsun)
  "$PY" -c "import pandas as pd; p = pd.read_parquet('/tmp/claude-0/data/profit_k5_2x_0.15.parquet'); p[~p.is_pons.astype(bool)].to_parquet('picks_top15.parquet')" || true
fi
if [ ! -f picks_x5w.parquet ]; then  # aday model (kullanıcı 31 Aralık, PROJE.md §4.16l): 5x etiketi + 14 gün ağırlık, Pons dışı en iyi %5
  "$PY" -c "import pandas as pd; p = pd.read_parquet('/tmp/claude-0/data/profit_k5_x5w_0.05.parquet'); p[~p.is_pons.astype(bool)].to_parquet('picks_x5w.parquet')" || true
fi

if [ ! -f bot_model.json ]; then
  log "botun modeli (karnenin 10 tohumlu modeli, son güne kadarki veriyle; bot veri dalından kendisi yükler, §4.16i)"
  "$PY" "$REPO/scripts/paper_export.py" fomo.db winners.parquet --out bot_model.json || rm -f bot_model.json
fi

log "zincir olayları (önceki haftaların dosyası veri dalından, eksikler indirilir)"
if [ ! -f events_top5.jsonl.gz ]; then
  for src in "$VERI/arastirma/haftalik/events_top5.jsonl.gz" "$VERI/arastirma/2026-11-10/events_top5.jsonl.gz"; do
    [ -f "$src" ] && { cp "$src" events_top5.jsonl.gz; break; }
  done
fi
"$PY" "$REPO/scripts/scorecard.py" fomo.db picks_top5.parquet events_top5.jsonl.gz --fetch > /dev/null
"$PY" "$REPO/scripts/scorecard.py" fomo.db picks_top15.parquet events_top5.jsonl.gz --top 0.15 --fetch > /dev/null || true
"$PY" "$REPO/scripts/scorecard.py" fomo.db picks_x5w.parquet events_top5.jsonl.gz --fetch > /dev/null || true

log "havuz derinliği (önceki haftaların ölçümü veri dalından, sadece yeni seçimler ölçülür)"
R=""
if [ -f pool_depth.parquet ]; then cp pool_depth.parquet pool_depth_onceki.parquet
elif [ -f "$VERI/arastirma/haftalik/pool_depth.parquet" ]; then
  cp "$VERI/arastirma/haftalik/pool_depth.parquet" pool_depth_onceki.parquet
fi
[ -f pool_depth_onceki.parquet ] && R="--reuse pool_depth_onceki.parquet"
"$PY" "$REPO/scripts/pool_depth.py" fomo.db picks_top5.parquet pool_depth.parquet $R | grep -v -E "^  [0-9]+/|^retry" || true
R15=""
if [ -f pool_depth_top15.parquet ]; then cp pool_depth_top15.parquet pool_depth_top15_onceki.parquet
elif [ -f "$VERI/arastirma/haftalik/pool_depth_top15.parquet" ]; then
  cp "$VERI/arastirma/haftalik/pool_depth_top15.parquet" pool_depth_top15_onceki.parquet
fi
[ -f pool_depth_top15_onceki.parquet ] && R15="--reuse pool_depth_top15_onceki.parquet"
"$PY" "$REPO/scripts/pool_depth.py" fomo.db picks_top15.parquet pool_depth_top15.parquet --top 0.15 $R15 | grep -v -E "^  [0-9]+/|^retry" || true

log "likidite kimde (aday seçimler, alış anı; PROJE.md §4.16f)"
RC=""
if [ -f lp_control_top15.parquet ]; then cp lp_control_top15.parquet lp_control_onceki.parquet
elif [ -f "$VERI/arastirma/haftalik/lp_control_top15.parquet" ]; then
  cp "$VERI/arastirma/haftalik/lp_control_top15.parquet" lp_control_onceki.parquet
fi
[ -f lp_control_onceki.parquet ] && RC="--reuse lp_control_onceki.parquet"
"$PY" "$REPO/scripts/lp_control.py" fomo.db picks_top15.parquet pool_depth_top15.parquet lp_control_top15.parquet --top 0.15 $RC || true

log "zincir geneli rug oranı (bütün V4 havuzları; 21 Aralık'a kadar veri dalında, sonrası zincirden; PROJE.md §4.16f)"
git -C "$VERI" sparse-checkout add '/arastirma/zincir/havuz_*' 2>/dev/null || true
"$PY" "$REPO/scripts/v4_chain.py" fetch fomo.db zincir 2026-12-22 "$(date -u -d yesterday +%F)" | tail -n 3 || true
"$PY" "$REPO/scripts/v4_chain.py" pools fomo.db zincir 2026-12-22 havuz_yeni.parquet || true
MR="$VERI/arastirma/zincir/havuz_*.parquet,havuz_yeni.parquet"

log "satış kontrolü (botun V4 satış simülasyonu, alışta ve satışta; önceki haftalar veri dalından; PROJE.md §4.16f)"
SR=""
if [ -f sellable_top15.parquet ]; then cp sellable_top15.parquet sellable_onceki.parquet
elif [ -f "$VERI/arastirma/haftalik/sellable_top15.parquet" ]; then
  cp "$VERI/arastirma/haftalik/sellable_top15.parquet" sellable_onceki.parquet
fi
[ -f sellable_onceki.parquet ] && SR="--reuse sellable_onceki.parquet"
"$PY" "$REPO/scripts/scorecard.py" fomo.db picks_top15.parquet events_top5.jsonl.gz --depth pool_depth_top15.parquet \
  --fees pool_depth_top15.parquet --v4-fee-floor 0.0148 --top 0.15 --only-pons 0 --only-v4 \
  --ctrl lp_control_top15.parquet --ctrl-stake self=25 --dump satis_dump.parquet > /dev/null || true
"$PY" "$REPO/scripts/sell_check.py" fomo.db satis_dump.parquet pool_depth_top15.parquet "$MR" sellable_top15.parquet $SR || true
SC=""
[ -f sellable_top15.parquet ] && SC="--sellable sellable_top15.parquet"

log "satış kontrolü, ana karnenin seçimleri (V4: yukarıdaki sonuç, yeni olanlar botun simülasyonuyla; V2/V3/havuzu bilinmeyen: transfer testi; DENETIM.md §7)"
K="--depth pool_depth.parquet --fees pool_depth.parquet --v4-fee-floor 0.0148"
S5R="sellable_top15.parquet"
if [ -f sellable_top5.parquet ]; then cp sellable_top5.parquet sellable5_onceki.parquet
elif [ -f "$VERI/arastirma/haftalik/sellable_top5.parquet" ]; then
  cp "$VERI/arastirma/haftalik/sellable_top5.parquet" sellable5_onceki.parquet
fi
[ -f sellable5_onceki.parquet ] && S5R="$S5R,sellable5_onceki.parquet"
"$PY" "$REPO/scripts/scorecard.py" fomo.db picks_top5.parquet events_top5.jsonl.gz $K --only-pons 0 --dump satis_dump5.parquet > /dev/null || true
"$PY" "$REPO/scripts/sell_check.py" fomo.db satis_dump5.parquet pool_depth.parquet "$MR" sellable_top5.parquet --reuse "$S5R" || true
SC5="$SC"  # ana karne (bütün seçimler): yeni kontrol çalışmazsa eski dosya
[ -f sellable_top5.parquet ] && SC5="--sellable sellable_top5.parquet"

log "aday model (5x etiketi + 14 gün ağırlık, §4.16l): derinlik ve satış kontrolü, ana karnenin ölçümleri + önceki haftalar veri dalından"
for f in pool_depth_x5w sellable_x5w; do
  if [ -f $f.parquet ]; then cp $f.parquet ${f}_onceki.parquet
  elif [ -f "$VERI/arastirma/haftalik/$f.parquet" ]; then cp "$VERI/arastirma/haftalik/$f.parquet" ${f}_onceki.parquet
  fi
done
"$PY" "$REPO/scripts/pool_depth.py" fomo.db picks_x5w.parquet pool_depth_x5w.parquet \
  --reuse pool_depth.parquet,pool_depth_top15.parquet,pool_depth_x5w_onceki.parquet | grep -v -E "^  [0-9]+/|^retry" || true
KX="--depth pool_depth_x5w.parquet --fees pool_depth_x5w.parquet --v4-fee-floor 0.0148 --only-pons 0 --anchor-from picks_top5.parquet"
rm -f sellable_x5w.parquet  # eski dosya kalırsa yeni seçimler kontrolsüz "satılabilir" sayılırdı
"$PY" "$REPO/scripts/scorecard.py" fomo.db picks_x5w.parquet events_top5.jsonl.gz $KX --dump satis_dump_x5w.parquet > /dev/null || true
"$PY" "$REPO/scripts/sell_check.py" fomo.db satis_dump_x5w.parquet pool_depth_x5w.parquet "$MR" sellable_x5w.parquet \
  --reuse sellable_top5.parquet,sellable_top15.parquet,sellable_x5w_onceki.parquet || true

log "karne"
{
  echo "# Haftalık karne $TODAY (scripts/weekly_exam.sh; ölçülen derinlik + havuz ücreti, PROJE.md §4.16b)"
  echo "## ANA YÖNTEM (kullanıcı, 11 Kasım): sadece Pons dışı seçimler + yan kural = aşağıda İKİNCİ blok"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC5 picks_top5.parquet events_top5.jsonl.gz $K --only-pons 0 --dump karne_dump.parquet
  echo; echo "## Ana yöntem kötümser: derinlik x0,5, alış 30 sn (ikinci blok)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC5 picks_top5.parquet events_top5.jsonl.gz $K --only-pons 0 --depth-scale 0.5 --delay 30
  echo; echo "## Aday kural (17 Aralık, §4.16e): ana yöntem, Uniswap V2 havuzlu coin alınmaz (ikinci blok)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC5 picks_top5.parquet events_top5.jsonl.gz $K --only-pons 0 --no-v2
  K15="--depth pool_depth_top15.parquet --fees pool_depth_top15.parquet --v4-fee-floor 0.0148 --top 0.15 --only-pons 0 --only-v4 --anchor-from picks_top5.parquet"
  echo; echo "## Aday kural (21 Aralık, §4.16f): Pons dışı, sadece Uniswap V4 havuzlu, en iyi %15 (ikinci blok; bota alma ölçütü: 4 ileri hafta, kötümser dahil hiç zarar haftası yok)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC picks_top15.parquet events_top5.jsonl.gz $K15 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  echo; echo "## Aday kural kötümser: derinlik x0,5, alış 30 sn (ikinci blok)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC picks_top15.parquet events_top5.jsonl.gz $K15 --depth-scale 0.5 --delay 30 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  KC="--ctrl lp_control_top15.parquet --ctrl-stake"
  echo; echo "## Aday kural 2 (22 Aralık, §4.16f): aday + likiditeyi coin kontratının kendisi eklediyse \$25 (ikinci blok; ölçüt aynı)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC picks_top15.parquet events_top5.jsonl.gz $K15 $KC self=25 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  echo; echo "## Aday kural 2 kötümser (ikinci blok)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC picks_top15.parquet events_top5.jsonl.gz $K15 $KC self=25 --depth-scale 0.5 --delay 30 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  echo; echo "## Aday kural 2 + pazar freni (22 Aralık, §4.16f): son satılan 20 seçimin %40'ı stake'in %80'inden fazlasını kaybettiyse yeni alış yok (ikinci blok; ölçüt aynı)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC picks_top15.parquet events_top5.jsonl.gz $K15 $KC self=25 --brake 20,0.4 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  echo; echo "## Aday kural 2 + pazar freni kötümser (ikinci blok)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC picks_top15.parquet events_top5.jsonl.gz $K15 $KC self=25 --brake 20,0.4 --depth-scale 0.5 --delay 30 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  echo; echo "## Aday kural 2 + iki fren (22 Aralık, §4.16f): pazar freni + zincir geneli fren (son 24 saatte likidite alan V4 havuzlarının %40'ı 3 saatte boşaltıldıysa yeni alış yok) (ikinci blok; ölçüt aynı)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC picks_top15.parquet events_top5.jsonl.gz $K15 $KC self=25 --brake 20,0.4 --market-rug "$MR" --market-rug-max 0.4 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  echo; echo "## Aday kural 2 + iki fren kötümser (ikinci blok)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC picks_top15.parquet events_top5.jsonl.gz $K15 $KC self=25 --brake 20,0.4 --market-rug "$MR" --market-rug-max 0.4 --depth-scale 0.5 --delay 30 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  echo; echo "## Aday kural 3 (22 Aralık, §4.16f): aday, likiditeyi coin kontratının kendisi eklediyse alınmaz (ikinci blok; ölçüt aynı)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC picks_top15.parquet events_top5.jsonl.gz $K15 $KC self=0 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  echo; echo "## Aday kural 3 kötümser (ikinci blok)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC picks_top15.parquet events_top5.jsonl.gz $K15 $KC self=0 --depth-scale 0.5 --delay 30 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  echo; echo "## Aday model (31 Aralık, §4.16l): ana yöntem, model 5x etiketi + son 14 güne ağırlık ile eğitilir (ikinci blok; ölçüt aynı)"
  if [ -f sellable_x5w.parquet ]; then
    "$PY" "$REPO/scripts/scorecard.py" fomo.db --sellable sellable_x5w.parquet picks_x5w.parquet events_top5.jsonl.gz $KX || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
    echo; echo "## Aday model kötümser: derinlik x0,5, alış 30 sn (ikinci blok)"
    "$PY" "$REPO/scripts/scorecard.py" fomo.db --sellable sellable_x5w.parquet picks_x5w.parquet events_top5.jsonl.gz $KX --depth-scale 0.5 --delay 30 || echo "  (bu aday bölümü çalışmadı; ana karne etkilenmez)"
  else
    echo "  (satış kontrolü çalışmadı: aday model ölçülmedi; ana karne etkilenmez)"
  fi
  echo; echo "## Karşılaştırma: eski yöntem (bütün seçimler, 5x'te hepsini sat = ilk blok)"
  "$PY" "$REPO/scripts/scorecard.py" fomo.db $SC5 picks_top5.parquet events_top5.jsonl.gz $K
} | tee "karne_$TODAY.txt"

if [ "${PUSH:-0}" = 1 ]; then
  log "veri dalına kaydet (arastirma/haftalik/)"
  H="$VERI/arastirma/haftalik"
  mkdir -p "$H"
  cp picks_top5.parquet events_top5.jsonl.gz pool_depth.parquet "karne_$TODAY.txt" "$H/"
  for f in picks_top15.parquet pool_depth_top15.parquet lp_control_top15.parquet sellable_top15.parquet sellable_top5.parquet bot_model.json \
           picks_x5w.parquet pool_depth_x5w.parquet sellable_x5w.parquet; do [ -f "$f" ] && cp "$f" "$H/"; done
  # arz kalıcı (PROJE.md §4.16h): veri dalındaki değer hiç değişmez, sadece yeni coinler eklenir; sonraki karneler aynısını okur
  "$PY" "$REPO/scripts/supply_keep.py" fomo.db "$VERI/supply.parquet" || true
  git -C "$VERI" add -A arastirma/haftalik supply.parquet
  git -C "$VERI" commit -q -m "Haftalık karne $TODAY (scripts/weekly_exam.sh)"
  for i in 1 2 3 4; do git -C "$VERI" push origin HEAD:veri && break; sleep $((2 ** i)); done
fi
