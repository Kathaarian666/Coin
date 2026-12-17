import sys,json,gzip,sqlite3,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/coin/scripts'); sys.argv=['x']
import scorecard as sc
W='/tmp/haftalik/'
pd.set_option('display.width',300,'display.max_columns',50,'display.max_rows',200)
db=sqlite3.connect(W+'fomo.db'); names={a.lower():i for i,a in db.execute("SELECT id,addr FROM names WHERE kind='token'")}
P=pd.read_parquet(W+'picks_top5.parquet').sort_values('ts'); a0=P.ts.min(); P=P[~P.is_pons.astype(bool)]
P['wk']=((P.ts-a0)//604800).astype(int)
D=pd.read_parquet(W+'pool_depth.parquet').set_index(['coin','ts'])
K=pd.read_parquet(W+'karne_dump.parquet').set_index(['coin','ts'])
want=set(P.coin); ev={}
for l in gzip.open(W+'events_top5.jsonl.gz','rt'):
    t,e=json.loads(l)
    if t in want and len(e)>=len(ev.get(t,[])): ev[t]=[tuple(x) for x in e]
rows=[]
for r in P.itertuples():
    if (r.coin,r.ts) not in K.index: continue
    tr=np.array(db.execute("SELECT ts,block,side,usd,amount FROM trades WHERE token=? ORDER BY ts",(names[r.coin],)).fetchall(),float)
    p=sc.path_of(tr,r.ts,10); k=K.loc[(r.coin,r.ts)]; d=D.loc[(r.coin,r.ts)] if (r.coin,r.ts) in D.index else {}
    if isinstance(d,pd.DataFrame): d=d.iloc[0]
    a=(tr[:,0]>r.ts)&(tr[:,0]<=r.ts+10800)
    o=dict(wk=r.wk,coin=r.coin[:8],day=pd.Timestamp(r.ts,unit='s').strftime('%m-%d %H:%M'),p=r.ret if 0 else round(getattr(r,'pct'),3),pl=k.pl,pl_yan=k.pl_yan,hit=k.hit,in_x=p['p_in']/p['pa'],n3=int(a.sum()),
      last_min=(tr[a,0].max()-r.ts)/60 if a.any() else 0,dep=d.get('depth_buy',np.nan),dex=d.get('depth_exit',np.nan),fb=d.get('fb_exit',np.nan),fs=d.get('fs_exit',np.nan),ven=str(d.get('venue_exit'))[:8],vb=str(d.get('venue_buy'))[:8],est=r.depth_usd)
    if p['t5'] is None:
        q=sc.time_exit(p,ev.get(r.coin)); o['fomo3']=p['p_fomo']/p['p_in']; o['ch3']=q/p['p_in']
        e=[x for x in ev[r.coin] if x[0]<=p['eb']]; o['nev']=sum(x[4]=='trade' for x in e); o['pull']=sum(x[4]=='pull' for x in e)
    rows.append(o)
R=pd.DataFrame(rows); R.to_parquet(S:='/tmp/claude-0/-home-claude/bed468ea-aaf6-5652-8408-d54c7138673d/scratchpad/picks.parquet')
R['zero']=(R.ch3==0); R['flat']=R.ch3.between(.8,1.25)
g=R.groupby('wk'); n=R[~R.hit].groupby('wk')
print(pd.DataFrame(dict(n=g.size(),hit=g.hit.mean()*100,pl=g.pl_yan.mean(),pl_hit=R[R.hit].groupby('wk').pl_yan.mean(),pl_no=n.pl_yan.mean(),zero=n.zero.mean()*100,flat=n.flat.mean()*100,fomo3=n.fomo3.median(),ch3=n.ch3.median(),dep=g.dep.median(),dex=g.dex.median(),n3=g.n3.median())).round(2).to_string())
print(R[R.wk>=11].drop(columns=['p','pl']).round(3).to_string())
