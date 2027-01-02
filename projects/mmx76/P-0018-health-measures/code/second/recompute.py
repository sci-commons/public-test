"""Independent recomputation of the NHANES shopping-list study, from PREREGISTRATION.md only.
Written by a second AI agent that hadn't seen the other code or the results. Only the two folder paths were changed afterwards.
Set DATA and WORK to folders (ending in /) outside the repository.
usage: recompute.py data | est <part> <nparts> | boot <part> <nparts> <R> <M> | table"""
import os,sys
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from scipy.linalg import cho_factor,cho_solve
from scipy import stats
D=os.environ['DATA']; O=os.environ['WORK']
R=[('1999-2000',''),('2001-2002','_B'),('2003-2004','_C'),('2005-2006','_D'),('2007-2008','_E')]
SEED=20270102

# ------------------------------------------------------------------ data
def rd(f):
    d=pd.read_sas(D+f+'.xpt',format='xport'); d['SEQN']=d.SEQN.astype(int); d=d.set_index('SEQN')
    return d.mask(d.select_dtypes('number').abs()<1e-10,0.0)
def yn(s): return s.map({1.:1.,2.:0.})
def either(a,b):
    return pd.Series(np.where((a==1)|(b==1),1.,np.where((a==0)&(b==0),0.,np.nan)),index=a.index)
def first(d,*names):
    for n in names:
        if n in d: return d[n]
    raise KeyError(names)
def mort(r):
    y=r.replace('-','_'); rows=[]
    for l in open(f'{D}NHANES_{y}_MORT_2019_PUBLIC.dat'):
        l=l.rstrip('\r\n')
        num=lambda a,b:(lambda t: float(t) if t not in('','.') else np.nan)(l[a-1:b].strip())
        rows.append((int(l[:6]),num(15,15),num(16,16),num(43,45),num(46,48)))
    return pd.DataFrame(rows,columns=['SEQN','elig','dead','mint','mexm']).set_index('SEQN')
BASIC=['age','female','educ','pir','partner']
QUEST=['health','smk_now','smk_ex','diab','chf','chd','stroke','lung','cancer','hbp','kidney','hosp','nowork','walk','memory','rbmi','rbmi2','dwt']
EXAM=['bmi','bmi2','ht','waist','arm','sbp','dbp','pulse']
LAB=['alb','alp','ast','alt','ggt','bili','bun','creat','a1c','uric','na','tc','hdl','crp','wbc','lymph','hgb','mcv','rdw','plt']
LOG=['alp','ast','alt','ggt','bili','bun','creat','a1c','crp','wbc']
C0=28.
def one(r,s):
    d=rd('DEMO'+s); i=d.index; g=lambda f:rd(f).reindex(i); x=pd.DataFrame(index=i)
    x['round']=r; x['exam']=d.RIDSTATR==2; x['strat']=d.SDMVSTRA; x['psu']=d.SDMVPSU
    x['w']=d.WTMEC4YR*2/3 if s in('','_B') else d.WTMEC2YR/(3 if s=='_C' else 2)
    x['age']=d.RIDAGEYR; x['female']=(d.RIAGENDR==2)*1.
    x['educ']=d.DMDEDUC2.where(d.DMDEDUC2<=5); x['pir']=d.INDFMPIR
    m=d.DMDMARTL; x['partner']=m.isin([1,6]).astype(float).where(m<=6)
    h=g('HUQ'+s); x['health']=h.HUQ010.where(h.HUQ010<=5); x['hosp']=yn(first(h,'HUQ070','HUD070','HUQ071'))
    q=g('SMQ'+s); ev,now=q.SMQ020,q.SMQ040
    ok=(ev==2)|((ev==1)&now.isin([1,2,3]))
    x['smk_now']=((ev==1)&now.isin([1,2])).astype(float).where(ok); x['smk_ex']=((ev==1)&(now==3)).astype(float).where(ok)
    q=g('DIQ'+s).DIQ010; x['diab']=q.map({1.:1.,2.:0.,3.:0.})
    q=g('MCQ'+s); x['chf']=yn(q.MCQ160B); x['chd']=either(yn(q.MCQ160C),yn(q.MCQ160E)); x['stroke']=yn(q.MCQ160F)
    x['lung']=either(yn(q.MCQ160G),yn(q.MCQ160K)); x['cancer']=yn(q.MCQ220)
    x['hbp']=yn(g('BPQ'+s).BPQ020); q=g('KIQ' if s=='' else 'KIQ_U'+s); x['kidney']=yn(first(q,'KIQ022','KIQ020'))
    q=g('PFQ'+s); x['nowork']=yn(first(q,'PFQ048','PFQ049')); x['memory']=yn(first(q,'PFQ056','PFQ057'))
    wk=first(q,'PFQ060B','PFQ061B'); eq=first(q,'PFQ055','PFQ054'); wv=wk.where(wk.between(1,4))
    wv[wk.isna()&(eq==1)]=4.; wv[wk.isna()&(eq!=1)&(d.RIDAGEYR<60)&(q.PFQ059==2)]=1.
    x['walk']=wv
    q=g('WHQ'+s); hh=q.WHD010.where(q.WHD010<100); w1=q.WHD020.where(q.WHD020<7000); w0=q.WHD050.where(q.WHD050<7000)
    x['rbmi']=703.07*w1/hh**2; x['rbmi2']=(x.rbmi-C0)**2; x['dwt']=w1-w0
    b=g('BMX'+s); x['bmi']=b.BMXBMI; x['bmi2']=(b.BMXBMI-C0)**2; x['ht']=b.BMXHT; x['waist']=b.BMXWAIST; x['arm']=b.BMXARMC
    b=g('BPX'+s); x['pulse']=b.BPXPLS
    for k,v in(('sbp','BPXSY'),('dbp','BPXDI')):
        a=b[[v+str(j) for j in(1,2,3,4)]]
        if k=='dbp': a=a.where(a>0)
        x[k]=a.iloc[:,1:].mean(axis=1).fillna(a.iloc[:,0])
    n={'':('LAB18','LAB10','LAB13','LAB13','LAB11','LAB25'),'_B':('L40_B','L10_B','L13_B','L13_B','L11_B','L25_B'),'_C':('L40_C','L10_C','L13_C','L13_C','L11_C','L25_C')}.get(s) or tuple(t+s for t in('BIOPRO','GHB','TCHOL','HDL','CRP','CBC'))
    c=g(n[0])
    for k,*v in(('alb','LBXSAL'),('alp','LBXSAPSI','LBDSAPSI'),('ast','LBXSASSI'),('alt','LBXSATSI'),('ggt','LBXSGTSI'),('bili','LBXSTB','LBDSTB'),('bun','LBXSBU'),('creat','LBXSCR','LBDSCR'),('uric','LBXSUA'),('na','LBXSNASI')): x[k]=first(c,*v)
    if s=='': x['creat']=1.013*x.creat+.147
    if s=='_D': x['creat']=.978*x.creat-.016
    x['a1c']=g(n[1]).LBXGH; x['tc']=g(n[2]).LBXTC; x['hdl']=first(g(n[3]),'LBDHDL','LBXHDD','LBDHDD'); x['crp']=g(n[4]).LBXCRP
    c=g(n[5]); 
    for k,v in(('wbc','LBXWBCSI'),('lymph','LBXLYPCT'),('hgb','LBXHGB'),('mcv','LBXMCVSI'),('rdw','LBXRDW'),('plt','LBXPLTSI')): x[k]=c[v]
    return x.join(mort(r))
def build():
    x=pd.concat([one(*t) for t in R]); x=x[x.exam&x.age.between(40,79)].copy()
    x['matched']=x.elig==1
    x['y']=((x.dead==1)&(x.mexm<=120)).astype(float)
    x['late']=x['round'].isin(['2005-2006','2007-2008'])
    print('skew',x[LAB].skew().sort_values(ascending=False).round(1).to_dict())
    print('nonpositive',{k:int((x[k]<=0).sum()) for k in LOG})
    for k in LOG: x[k]=np.log(x[k].where(x[k]>0,x[k][x[k]>0].min()).where(x[k].notna()))
    x.to_pickle(O+'people.pkl'); return x

# ------------------------------------------------------------------ model
RULES='ABC'
LAM=10.**np.arange(-1,4.01,.25)
def ridge(Z,y,pen,lams=LAM):
    """Z has the intercept first; minimises -loglik + lam/2 sum(pen*b^2). Runs from heavy to light shrinkage with warm starts.
    Returns the b with the lowest AICc on the grid (rule A, the main one), and two checks on the grid's lower end:
    rule B, lowest AICc with lam>=1; rule C, the first dip in AICc coming from heavy shrinkage."""
    n,p=Z.shape; b=np.zeros(p); m=y.mean(); b[0]=np.log(m/(1-m)); best={k:(np.inf,b,np.nan) for k in RULES}; out=[]; rising=False
    def ll(b,lam): e=Z@b; return y@e-np.logaddexp(0,e).sum(), .5*lam*(pen*b*b).sum()
    for lam in lams[::-1]:
        P=lam*pen; l,q=ll(b,lam); obj=q-l
        for it in range(60):
            e=Z@b; pr=1/(1+np.exp(-e)); v=pr*(1-pr); H=(Z.T*v)@Z; A=H.copy(); A[np.diag_indices(p)]+=P+1e-9
            cf=cho_factor(A,check_finite=False); st=cho_solve(cf,Z.T@(y-pr)-P*b,check_finite=False); t=1.
            while True:
                nb=b+t*st; l,q=ll(nb,lam); no=q-l
                if no<=obj+1e-9 or t<1e-6: break
                t/=2
            done=abs(obj-no)<1e-7*max(1,abs(no)); b,obj=nb,no
            if done: break
        k=np.trace(cho_solve(cf,H,check_finite=False))
        a=-2*l+2*k+(2*k*(k+1)/(n-k-1) if n-k-1>0 else np.inf); out.append((lam,k,a))
        t=(a,b.copy(),lam)
        if a<best['A'][0]: best['A']=t
        if lam>=.999 and a<best['B'][0]: best['B']=t
        if a>=best['C'][0]: rising=True
        elif not rising: best['C']=t
    return [best[k][1] for k in RULES],[best[k][2] for k in RULES],out
PRICE={'B':450,'Q':25,'E':50,'L':100}; SETS=['','Q','E','L','QE','QL','EL','QEL']; BUD=[100000,1000000]
NAME=lambda s:'basics'+''.join('+'+{'Q':'questions','E':'exam','L':'blood'}[c] for c in s)
size=lambda s,b:b//(450+sum(PRICE[c] for c in s))
ALLV=BASIC+QUEST+EXAM+LAB
IDX={s:[ALLV.index(v) for v in BASIC+(QUEST if'Q'in s else[])+(EXAM if'E'in s else[])+(LAB if'L'in s else[])] for s in SETS}
LI=[ALLV.index(v) for v in LAB]
class Data:
    def __init__(s):
        x=pd.read_pickle(O+'people.pkl'); x=x[x.matched]; s.x=x
        s.tr,s.te=x[~x.late],x[x.late]; s.X=[t[ALLV].to_numpy(float) for t in(s.tr,s.te)]
        s.y=[t.y.to_numpy() for t in(s.tr,s.te)]; s.w=[t.w.to_numpy() for t in(s.tr,s.te)]; s.r=[t['round'].to_numpy() for t in(s.tr,s.te)]
        s.h=[t.strat.to_numpy().astype(int) for t in(s.tr,s.te)]; s.c=[(t.strat*100+t.psu).to_numpy().astype(int) for t in(s.tr,s.te)]
def centre(X,w,r):
    X=X.copy()
    for k in np.unique(r):
        i=np.where((r==k)&(w>0))[0]; S=X[np.ix_(i,LI)]; o=~np.isnan(S); W=w[i][:,None]*o
        X[np.ix_(r==k,LI)]-=np.nansum(np.where(o,S,0)*W,0)/W.sum(0)
    return X
def study(X,y,idx,s,Xt):
    """fit one imitated study, give chances for the tested people"""
    A=X[np.ix_(idx,IDX[s])]; yy=y[idx]; o=~np.isnan(A); mu=np.where(o,A,0).sum(0)/np.maximum(o.sum(0),1)
    A=np.where(o,A-mu,0); sd=A.std(0); g=sd>1e-10; A=A[:,g]/sd[g]
    Z=np.column_stack([np.ones(len(A)),A]); pen=np.r_[0,np.ones(len(g))]; pen[1:3]=0; pen=pen[np.r_[True,g]]
    b,lam,_=ridge(Z,yy,pen); T=Xt[:,np.array(IDX[s])[g]]; T=np.where(np.isnan(T),0,(T-mu[g])/sd[g])
    return [q[0]+T@q[1:] for q in b],lam
def share(e,y,w):
    p=1/(1+np.exp(-e)); yb=w@y/w.sum(); return 1-(w@(y-p)**2)/(w@(y-yb)**2)
def cstat(e,y,w):
    u,inv=np.unique(e,return_inverse=True); a=np.bincount(inv,w*y); c=np.bincount(inv,w*(1-y)); below=np.cumsum(c)-c
    return (a@(below+c/2))/(a.sum()*c.sum())
def draws(rng,w,n): 
    cw=np.cumsum(w); return np.minimum(np.searchsorted(cw,rng.random(n)*cw[-1],side='right'),len(w)-1)
def est(part,nparts,M=1000):
    d=Data(); X,Xt=centre(d.X[0],d.w[0],d.r[0]),centre(d.X[1],d.w[1],d.r[1]); rows=[]
    for m in range(part,M,nparts):
        rng=np.random.default_rng([SEED,1,m]); idx=draws(rng,d.w[0],2222)
        for b in BUD:
            for s in SETS:
                n=size(s,b); e,lam=study(X,d.y[0],idx[:n],s,Xt)
                rows+=[(k,m,b,s,n,share(e[j],d.y[1],d.w[1]),cstat(e[j],d.y[1],d.w[1]) if m<200 else np.nan,lam[j]) for j,k in enumerate(RULES)]
    pd.DataFrame(rows,columns='rule m b s n r2 c lam'.split()).to_pickle(f'{O}est{part}.pkl')
ARMS=[(1000000,s) for s in('Q','E','L','QL','QE')]+[(100000,'Q'),(100000,'')]
HYP=[('H1a questions - exam',0,1),('H1b questions - blood',0,2),('H2 questions - basics, $100,000',5,6),('H3a questions+blood - questions',3,0),('H3b questions+blood - questions+exam',3,4)]
def raowu(rng,h,c,w):
    f=np.zeros(len(w))
    for k in np.unique(h):
        u=np.unique(c[h==k]); n=len(u); t=rng.choice(u,n-1)
        for q in u: f[c==q]=n/(n-1)*(t==q).sum()
    return f*w
def boot(part,nparts,RR,M):
    d=Data(); res=[]
    for r in range(part,RR,nparts):
        rng=np.random.default_rng([SEED,2,r]); w,wt=(raowu(rng,d.h[j],d.c[j],d.w[j]) for j in(0,1))
        k=w>0; kt=wt>0; X,Xt=centre(d.X[0][k],w[k],d.r[0][k]),centre(d.X[1][kt],wt[kt],d.r[1][kt]); y,yt=d.y[0][k],d.y[1][kt]
        for m in range(M):
            idx=draws(rng,w[k],2222)
            f=[study(X,y,idx[:size(s,b)],s,Xt)[0] for b,s in ARMS]
            res+=[[k,r,m]+[share(e[j],yt,wt[kt]) for e in f] for j,k in enumerate(RULES)]
        if r%10==part: pd.DataFrame(res).to_pickle(f'{O}boot{part}.pkl'); print(r,flush=True)
    pd.DataFrame(res).to_pickle(f'{O}boot{part}.pkl'); print('done',flush=True)

# ------------------------------------------------------------------ tables
def table():
    import glob
    out=[]; x=pd.read_pickle(O+'people.pkl')
    for nm,g in list(x.groupby('round'))+[('1999-2004',x[~x.late]),('2005-2008',x[x.late])]:
        k=g[g.matched]; out+=[('people',nm,'examined 40-79',len(g)),('people',nm,'matched',len(k)),('people',nm,'died within ten years',int(k.y.sum())),('people',nm,'weighted rate',(k.w*k.y).sum()/k.w.sum())]
    EE=pd.concat([pd.read_pickle(f) for f in glob.glob(O+'est?.pkl')]); BB=pd.concat([pd.read_pickle(f) for f in glob.glob(O+'boot?.pkl')]); d=Data()
    for k in RULES:
      E=EE[EE.rule==k]; B=BB[BB[0]==k].drop(columns=0); B.columns=range(B.shape[1]); T={'A':'','B':' [check: lambda>=1]','C':' [check: first dip]'}[k]
      for (b,s),g in E.groupby(['b','s'],sort=False):
          t=f'${b:,} {NAME(s)}'; out+=[('share'+T,t,'people',g.n.iloc[0]),('share'+T,t,'studies',len(g)),('share'+T,t,'share explained',g.r2.mean()),('share'+T,t,'median lambda',g.lam.median()),('share'+T,t,'% at lowest lambda',100*(g.lam<LAM[0]*1.01).mean()),('share'+T,t,'SD across studies',g.r2.std()),('share'+T,t,'C statistic',g.c.mean())]
      V=E.pivot(index='m',columns=['b','s'],values='r2')
      df=len(np.unique(d.c[1]))-len(np.unique(d.h[1])); tq=stats.t.ppf(.975,df); out+=[('interval'+T,'all','df',df),('interval'+T,'all','t multiplier',tq)]
      A=B.iloc[:,2:].to_numpy(); M=B.groupby(0).size().iloc[0]
      out+=[('interval'+T,'all','resamples',B[0].nunique()),('interval'+T,'all','studies per resample',M)]
      for nm,i,j in HYP:
          a,c=V[ARMS[i]],V[ARMS[j]]; dd=pd.Series(A[:,i]-A[:,j]).groupby(B[0].to_numpy()); mv=dd.mean().var(); nz=(dd.var()/M).mean(); v=max(mv-nz,.1*mv); D0=(a-c).mean(); se=v**.5
          out+=[('H'+T,nm,'first',a.mean()),('H'+T,nm,'second',c.mean()),('H'+T,nm,'difference',D0),('H'+T,nm,'lower 95%',D0-tq*se),('H'+T,nm,'upper 95%',D0+tq*se),('H'+T,nm,'SE',se),('H'+T,nm,'raw SD of resample means',mv**.5),('H'+T,nm,'noise share of variance',nz/mv),('H'+T,nm,'mean of resamples',dd.mean().mean()),('H'+T,nm,'MC SE of difference',(a-c).std()/len(a)**.5)]
    o=pd.DataFrame(out,columns=['part','row','quantity','value']); o.to_csv(O+'recomputed.tsv',sep='\t',index=False,float_format='%.6f')
    pd.set_option('display.width',200); 
    for p,g in o.groupby('part',sort=False): print(g.pivot(index='row',columns='quantity',values='value')[list(dict.fromkeys(g.quantity))].reindex(list(dict.fromkeys(g.row))).round(4).to_string(),'\n')
if __name__=='__main__':
    a=sys.argv
    if a[1]=='data':
        x=build(); print(x.groupby('round').agg(n=('y','size'),matched=('matched','sum'),d=('y','sum')))
        print(x.groupby('late').agg(n=('y','size'),matched=('matched','sum')))
        k=x[x.matched]; print((k.groupby('round')[ALLV].apply(lambda g:g.isna().mean())*100).T.round(1).to_string()); print(k.groupby('round')[ALLV].mean().T.round(3).to_string())
    elif a[1]=='est': est(int(a[2]),int(a[3]))
    elif a[1]=='boot': boot(*map(int,a[2:6]))
    else: table()
