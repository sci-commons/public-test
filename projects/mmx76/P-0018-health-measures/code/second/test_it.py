"""Checks of recompute.py against scikit-learn and statsmodels. Run in this folder, after 'recompute.py data'."""
import time
from recompute import *
from sklearn.linear_model import LogisticRegression
import statsmodels.api as sm
from sklearn.metrics import roc_auc_score
d=Data(); X,Xt=centre(d.X[0],d.w[0],d.r[0]),centre(d.X[1],d.w[1],d.r[1])
rng=np.random.default_rng(5); idx=draws(rng,d.w[0],2222)
# ridge against sklearn: unpenalised age/sex mimicked by scaling those columns up
for n,s in((1600,'QEL'),(210,'Q')):
    A=X[np.ix_(idx[:n],IDX[s])]; A=np.where(np.isnan(A),np.nanmean(A,0),A); A=(A-A.mean(0))/A.std(0); y=d.y[0][idx[:n]]
    Z=np.column_stack([np.ones(n),A]); pen=np.ones(Z.shape[1]); pen[:3]=0
    for lam in(1.,31.6):
        b,_,o=ridge(Z,y,pen,np.array([lam])); S=A.copy(); S[:,:2]*=1e3
        m=LogisticRegression(C=1/lam,tol=1e-10,max_iter=20000,solver='newton-cholesky').fit(S,y); c=m.coef_[0].copy(); c[:2]*=1e3
        print(s,lam,'max |diff| sklearn',abs(c-b[0][1:]).max(),'edf',o[0][1])
n=2222; A=X[np.ix_(idx,IDX[''])]; A=np.where(np.isnan(A),np.nanmean(A,0),A);A=(A-A.mean(0))/A.std(0); Z=np.column_stack([np.ones(n),A])
b,_,o=ridge(Z,d.y[0][idx],np.ones(6),np.array([1e-9])); m=sm.Logit(d.y[0][idx],Z).fit(disp=0); print('statsmodels',abs(m.params-b[0]).max(),'edf',o[0][1],'AICc',o[0][2],m.aic+2*6*7/(n-7))
e=study(X,d.y[0],idx[:1739],'QL',Xt)[0][0]; print('C',cstat(e,d.y[1],d.w[1]),roc_auc_score(d.y[1],e,sample_weight=d.w[1]))
