import sqlite3,numpy as np,pandas as pd
pd.set_option('display.width',260,'display.max_columns',40)
db=sqlite3.connect('/tmp/haftalik/fomo.db'); a=int(pd.Timestamp('2026-09-10').timestamp())
m=pd.read_sql(f"""WITH f AS (SELECT token,MIN(ts) t0 FROM trades GROUP BY token)
SELECT CAST((t.ts-{a})/604800 AS INT) wk,COUNT(*) islem,COUNT(DISTINCT t.token) coin,COUNT(DISTINCT trader) cuzdan,SUM(CASE WHEN side=1 THEN usd END)/1000 alim_bin,
SUM(CASE WHEN side=1 AND t.ts-f.t0<86400 THEN usd END)/1000 yeni_alim_bin FROM trades t JOIN f ON f.token=t.token WHERE t.ts>={a} GROUP BY wk""",db)
n=pd.read_sql(f"SELECT CAST((t0-{a})/604800 AS INT) wk,COUNT(*) yeni_coin FROM (SELECT MIN(ts) t0 FROM trades GROUP BY token) WHERE t0>={a} GROUP BY wk",db)
m=m.merge(n); m['yeni_pay']=100*m.yeni_alim_bin/m.alim_bin; print(m.round(1).to_string())
S='/tmp/claude-0/-home-claude/bed468ea-aaf6-5652-8408-d54c7138673d/scratchpad/'
d=pd.read_parquet(S+'all.parquet'); o=pd.read_parquet('/tmp/venue.parquet').drop_duplicates('c').set_index('c')
d['v']=d.coin.map(o.v); z=d[(d.wk>=11)&(d.mx3>=5)]; print(z[['wk','coin','is_pons','p','pct','mx3','last3','v']].round(2).to_string())
x=d[(d.wk>=8)&~d.is_pons]; x=x.assign(h2=x.mx3>=2,h5=x.mx3>=5); print(x.groupby(['wk','v']).agg(n=('p','size'),h2=('h2','mean'),h5=('h5','sum'),p=('p','mean')).round(2).to_string())
f=pd.read_parquet('/tmp/fix.parquet'); f['v2']=f.v=='V2'
g=f.groupby('wk'); t=pd.DataFrame(dict(n=g.size(),eski=g.pl.sum(),duz=g.pl_both.sum(),v2=g.v2.sum(),v2suz=f[~f.v2].groupby('wk').pl_both.sum())); print(t.round(0).to_string())
