import sys,sqlite3,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/home/claude/coin/scripts'); from exit_truth import rpc,logs,word
T="0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"; SYNC="0x1c411e9a96e071241c2f21f7726b17ae89e3cab4c78be50e062b03a9fffbbad1"
V3="0xc42079f94a6350d7e6235f29174924f928cc2ac818eb64fed8004e115fbcca67"; V4="0x40e9cecb9f5f1f1c5b9c97dec2917b7ee92e57ba5563708daca94dd84ad7112f"
BURN="0xdccd412f0b1252819cb1fd330b93224ca42612892bb3f4f789976e6d81936496"
db=sqlite3.connect('/tmp/haftalik/fomo.db'); names={a.lower():i for i,a in db.execute("SELECT id,addr FROM names WHERE kind='token'")}
d=pd.read_parquet('/tmp/claude-0/-home-claude/bed468ea-aaf6-5652-8408-d54c7138673d/scratchpad/all.parquet'); d=d[(d.wk>=0)&~d.is_pons]; d['pick']=d.pct>=.95
WE=None
def venue(c,t):
    b=db.execute("SELECT block FROM trades WHERE token=? AND ts<=? AND side=1 ORDER BY ts DESC LIMIT 1",(names[c],t)).fetchone()[0]; return b
def one(a):
    c,t,b,wk,pick=a
    try:
        for l in rpc('eth_getLogs',[{"fromBlock":hex(b),"toBlock":hex(b),"address":c,"topics":[T]}]):
            rc=rpc('eth_getTransactionReceipt',[l['transactionHash']])['logs']
            src={'0x'+x['topics'][1][-40:] for x in rc if x['address']==c and x['topics'][0]==T}
            for x in rc:
                if x['address'] in src and x['topics'][0]==SYNC:
                    pool=x['address']; t0='0x'+rpc('eth_call',[{"to":pool,"data":"0x0dfe1681"},"latest"])[-40:]; is0=t0==c
                    t1='0x'+rpc('eth_call',[{"to":pool,"data":"0xd21220a7"},"latest"])[-40:]
                    S=[(int(y['blockNumber'],16),word(y['data'],1 if is0 else 0),y['transactionHash']) for y in logs(b,b+int(10800*9.93),[SYNC],pool)]
                    q0=S[0][1]; q=[z for z in S if z[1]<.1*q0]
                    r=dict(v='V2',pool=pool,quote=(t1 if is0 else t0)[:8],q0=q0/1e18,qend=S[-1][1]/1e18,pullmin=(q[0][0]-b)/9.93/60 if q else np.nan)
                    if q:
                        z=rpc('eth_getTransactionByHash',[q[0][2]]); r['who']=z['from']; rr=rpc('eth_getTransactionReceipt',[q[0][2]])['logs']; r['burn']=any(y['topics'][0]==BURN for y in rr); r['sel']=z['input'][:10]
                    return dict(c=c,wk=wk,pick=pick,**r)
            for x in rc:
                if x['topics'][0]==V3 and x['address'] in src: return dict(c=c,wk=wk,pick=pick,v='V3')
            if any(x['topics'][0]==V4 for x in rc): return dict(c=c,wk=wk,pick=pick,v='V4')
        return dict(c=c,wk=wk,pick=pick,v='?')
    except Exception as e: return dict(c=c,wk=wk,pick=pick,v='hata')
x=d[d.wk>=8]; x=pd.concat([x,d[(d.wk.isin([2,4,6,7]))].groupby('wk').sample(60,random_state=2)])
J=[(r.coin,r.ts,venue(r.coin,r.ts),r.wk,r.pick) for r in x.itertuples()]
with ThreadPoolExecutor(6) as ex: o=pd.DataFrame(list(ex.map(one,J)))
o.to_parquet('/tmp/venue.parquet'); pd.set_option('display.width',260,'display.max_columns',40)
print(pd.crosstab(o.wk,o.v)); print('SEÇİM'); print(pd.crosstab(o[o.pick].wk,o[o.pick].v))
v=o[o.v=='V2']; print(v.groupby('wk').agg(n=('c','size'),cekilen=('pullmin',lambda s:s.notna().mean()),dk=('pullmin','median'),burn=('burn',lambda s:s.eq(True).sum())).round(2))
print(v[v.pick].drop(columns='v').round(3).to_string()); print('farklı çeken cüzdan',v.who.nunique(),v.who.value_counts().head(5).to_dict()); print(v.sel.value_counts().head())
