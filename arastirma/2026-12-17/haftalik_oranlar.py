import sys,pandas as pd,numpy as np
from sklearn.metrics import roc_auc_score as auc
pd.set_option('display.width',260,'display.max_columns',40)
d=pd.read_parquet(sys.argv[1]+'/all.parquet'); d=d[d.wk>=0]
d['h2']=d.mx3>=2; d['h5']=d.mx3>=5; d['dead']=d.last3<.3
d['lab']=d.t2x_h.notna()
def f(g):
    s=g[g.pct>=.95]
    return pd.Series(dict(n=len(g),h2=g.h2.mean()*100,h5=g.h5.mean()*100,n5=g.h5.sum(),last=g.last3.median(),
     auc2=auc(g.h2,g.p) if g.h2.nunique()>1 else np.nan,auc5=auc(g.h5,g.p) if g.h5.nunique()>1 else np.nan,pmean=g.p.mean()*100,lab=g.lab.mean()*100,
     pk=len(s),pk_p=s.p.mean()*100,pk_lab=s.lab.mean()*100,pk2=s.h2.mean()*100,pk5=s.h5.mean()*100,pkmx=s.mx3.median(),pklast=s.last3.median(),pkdead=s.dead.mean()*100))
for nm,g in [('HEPSI',d),('PONS DISI',d[~d.is_pons]),('PONS',d[d.is_pons])]:
    print(nm);print(g.groupby('wk').apply(f).round(2).to_string())
