import sys,json,gzip,sqlite3,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
sys.path.insert(0,'/home/claude/coin/scripts'); sys.argv=['x']
import scorecard as sc
from exit_truth import rpc,logs,word
T="0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
V3="0xc42079f94a6350d7e6235f29174924f928cc2ac818eb64fed8004e115fbcca67"; SYNC="0x1c411e9a96e071241c2f21f7726b17ae89e3cab4c78be50e062b03a9fffbbad1"
W='/tmp/haftalik/'; pd.set_option('display.width',250,'display.max_columns',50)
db=sqlite3.connect(W+'fomo.db'); names={a.lower():i for i,a in db.execute("SELECT id,addr FROM names WHERE kind='token'")}
P=pd.read_parquet(W+'picks_top5.parquet').sort_values('ts'); a0=P.ts.min(); P['wk']=((P.ts-a0)//604800).astype(int); P=P[~P.is_pons.astype(bool)]
D=pd.read_parquet(W+'pool_depth.parquet').drop_duplicates(['coin','ts']).set_index(['coin','ts'])
K=pd.read_parquet(W+'karne_dump.parquet').set_index(['coin','ts'])
want=set(P.coin); ev={}
for l in gzip.open(W+'events_top5.jsonl.gz','rt'):
    t,e=json.loads(l)
    if t in want and len(e)>=len(ev.get(t,[])): ev[t]=[tuple(x) for x in e]
med=float(np.nanmedian(P.depth_usd))
def trades(c): return np.array(db.execute("SELECT ts,block,side,usd,amount FROM trades WHERE token=? ORDER BY ts",(names[c],)).fetchall(),float)
def v23(c,tr,p):
    """(tür, alış derinliği $, çıkış derinliği $, çıkış/son fomo fiyat oranı)"""
    bl=tr[(tr[:,2]==1)&(tr[:,1]<=p['ab'])][-4:]
    dec=int(rpc('eth_call',[{"to":c,"data":"0x313ce567"},"latest"]),16)
    for r in bl[::-1]:
        b=int(r[1]); done=set()
        for l in rpc('eth_getLogs',[{"fromBlock":hex(b),"toBlock":hex(b),"address":c,"topics":[T]}]):
            h=l['transactionHash']
            if h in done: continue
            done.add(h); rc=rpc('eth_getTransactionReceipt',[h])['logs']
            src={'0x'+x['topics'][1][-40:] for x in rc if x['address']==c and x['topics'][0]==T}
            for x in rc:
                if x['address'] in src and x['topics'][0] in (V3,SYNC):
                    pool=x['address']; kind='V3' if x['topics'][0]==V3 else 'V2'
                    is0='0x'+rpc('eth_call',[{"to":pool,"data":"0x0dfe1681"},"latest"])[-40:]==c
                    L=logs(b,p['eb'] if p['t5'] is None else p['hb'],[x['topics'][0]],pool)
                    S=[]
                    for y in L:
                        d=y['data']
                        if kind=='V2': t,q=(word(d,0),word(d,1)) if is0 else (word(d,1),word(d,0))
                        else:
                            s=word(d,2)/2**96; liq=word(d,3); t,q=(liq/s,liq*s) if is0 else (liq*s,liq/s)
                        if t: S.append((int(y['blockNumber'],16),t,q/t))
                    at=lambda bb:[z for z in S if z[0]<=bb][-1]
                    i=at(max(p['ab'],b)); 
                    if p['t5'] is not None: o=at(p['hb']); return kind,i[1]*p['p_in'],o[1]*5*p['pa'],1.0,len(S)
                    lf=at(max(p['last_fomo'],b)); o=at(p['eb']); rt=o[2]/lf[2]
                    return kind,i[1]*p['p_in'],o[1]*p['p_fomo']*rt,rt,len(S)
    return None
def exit_main(p,e):
    """ana havuz: bildirimden sonra en çok işlem gören, likiditesi çekilmemiş havuz"""
    up=[x for x in e if x[0]<=p['eb']]; TT=[x for x in up if x[4]=='trade']
    if not TT: return p['p_fomo'],False
    for v,_ in Counter(x[2] for x in TT).most_common(1):
        tv=[x for x in TT if x[2]==v]; last=tv[-1]
        if any(x[4]=='pull' and x[2]==v and x[:2]>last[:2] for x in up): return 0.0,False
        a=[x for x in tv if x[0]<=p['last_fomo']] or tv[:1]
        return p['p_fomo']*last[3]/a[-1][3],v!=TT[-1][2]
    return 0.0,False
def one(r):
    if (r[0],r[1]) not in K.index: return None
    return r
J=[]
for r in P.itertuples():
    if (r.coin,r.ts) not in K.index: continue
    tr=trades(r.coin); p=sc.path_of(tr,r.ts,10); J.append((r,tr,p))
V={}
def f(j):
    r,tr,p=j
    if any(x[4]=='trade' for x in ev.get(r.coin,[])): return None
    try: return v23(r.coin,tr,p)
    except Exception as x: return ('HATA '+str(x)[:60],np.nan,np.nan,1.0,0)
with ThreadPoolExecutor(3) as ex: res=list(ex.map(f,J))
out=[]
for (r,tr,p),v in zip(J,res):
    k=K.loc[(r.coin,r.ts)]; k=k.iloc[0] if isinstance(k,pd.DataFrame) else k
    d=D.loc[(r.coin,r.ts)].to_dict() if (r.coin,r.ts) in D.index else {}
    o=dict(wk=r.wk,coin=r.coin[:8],full=r.coin,hit=bool(k.hit),pl=k.pl_yan,pl_main=k.pl_yan,pl_both=k.pl_yan,v=v[0] if v else 'V4',est=r.depth_usd,dep=v[1] if v else d.get('depth_buy',np.nan),dex=v[2] if v else d.get('depth_exit',np.nan),rt=v[3] if v else np.nan,ns=v[4] if v else -1)
    e0=r.depth_usd if np.isfinite(r.depth_usd) and r.depth_usd>0 else med
    if not k.hit:
        g=lambda m:tuple(max(d.get(f'f{s}_{m}') if d.get(f'f{s}_{m}') is not None and np.isfinite(d.get(f'f{s}_{m}',np.nan)) else 0,.0148) for s in 'bs')
        if not v:
            base=sc.time_exit(p,ev[r.coin]); px,side=exit_main(p,ev[r.coin])
            if base==0 and px>0:
                ff,_=sc.fee_factors(p,{'exit':g('buy')})
                dd=d.get('depth_exit',np.nan) if not side and d.get('depth_exit',0)>500 else d.get('depth_buy',np.nan)
                o['pl_main']=o['pl_both']=sc.net(100,e0,[(1.,px*ff['exit'],dd)],p['p_in'],p['pa'],d.get('depth_buy',np.nan))-100; o['why']='ana havuz yaşıyor'
        elif np.isfinite(v[1]):
            ff,_=sc.fee_factors(p,{})
            o['pl_both']=sc.net(100,e0,[(1.,p['p_fomo']*v[3]*ff['exit'],v[2])],p['p_in'],p['pa'],v[1])-100
    elif v and np.isfinite(v[1]):
        o['pl_both']=k.pl_yan # 5x olanlar: dokunma
    out.append(o)
o=pd.DataFrame(out); o.to_parquet('/tmp/fix.parquet')
print(o.v.value_counts()); print(o.groupby('wk').agg(n=('pl','size'),eski=('pl','sum'),ana=('pl_main','sum'),ikisi=('pl_both','sum'),v23=('v',lambda x:(x!='V4').sum())).round(0).to_string())
print(o[(o.pl!=o.pl_both)&(o.wk>=5)].drop(columns='full').round(2).to_string())
