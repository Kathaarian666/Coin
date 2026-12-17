import sys,sqlite3,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/coin/scripts')
import rise_study
from sklearn.ensemble import HistGradientBoostingClassifier as H
from sklearn.metrics import roc_auc_score
DAY=86400
db=sqlite3.connect('/tmp/haftalik/fomo.db')
df=rise_study.load('/tmp/haftalik/winners.parquet',None,5).sort_values('ts').reset_index(drop=True)
cols=[c for c in rise_study.CHOSEN if c in df]
names={a.lower():i for i,a in db.execute("SELECT id,addr FROM names WHERE kind='token'")}
end=db.execute('SELECT MAX(ts) FROM trades').fetchone()[0]
def get(i):
    a=np.array(db.execute('SELECT ts,side,usd,amount FROM trades WHERE token=? ORDER BY ts',(i,)).fetchall(),float)
    return a[:,0],a[:,1],np.where(a[:,3]>0,a[:,2]/np.where(a[:,3]>0,a[:,3],1),np.nan),a[:,2]
R=[]
for c,t in zip(df.coin,df.ts):
    ts,s,p,u=get(names[c])
    ok=np.isfinite(p)&(p>0); b=ok&(s==1)
    pa=p[b&(ts<=t)][-1]; pin=p[b&(ts<=t+10)][-1]
    w=b&(ts>t+10)&(ts<=t+10800); q=p[w]
    m=np.minimum(q[1:],q[:-1]).max()/pa if len(q)>1 else 0
    a=ok&(ts<=t+10800); last=np.median(p[a][-5:])/pa
    aft=(ts>t)&(ts<=t+10800)
    R.append((m,last,pin/pa,aft.sum(),u[aft&(s==1)].sum(),(ts[aft].max()-t)/60 if aft.any() else 0, t+10800<end))
df[['mx3','last3','slip','n3','usd3','alive','full']]=R
df=df[df.full.astype(bool)].reset_index(drop=True)
df['wk']=((df.ts-pd.Timestamp('2026-09-10').timestamp())//(7*DAY)).astype(int)
df['p']=np.nan;df['pct']=np.nan
past=[]
cut=pd.Timestamp('2026-09-10').value/1e9
for d in sorted(df.day.unique()):
    if d<cut//DAY: continue
    st=d*DAY; T=df[df.ts<st-6*3600]; te=df[df.day==d]
    y=T.t2x_h.notna()&(T.ts+3600*T.t2x_h.fillna(0)<st)
    f=H(max_iter=200,learning_rate=.05,max_leaf_nodes=15,min_samples_leaf=40,random_state=0).fit(T[cols],y)
    p=f.predict_proba(te[cols])[:,1]
    ref=np.concatenate(past[-2:]) if past else f.predict_proba(T[T.day>=d-2][cols])[:,1]
    df.loc[te.index,'p']=p; df.loc[te.index,'pct']=np.searchsorted(np.sort(ref),p)/len(ref); past.append(p)
df.to_parquet(sys.argv[1]+'/all.parquet')
