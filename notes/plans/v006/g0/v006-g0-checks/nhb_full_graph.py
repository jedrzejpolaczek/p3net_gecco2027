"""Check L6 (NHB): is the measured dependency graph full under threshold D_rank > 0 (G1-7) on the 3-seed mean table?
Seed-222 view: nhb_dep.py. Run: python -I nhb_full_graph.py implementation/experiments/data/cache/nashpobench2
"""
import itertools, pickle, sys
from pathlib import Path
import numpy as np
ROOT=Path(sys.argv[1]); bench=pickle.load(open(ROOT/"bench12.pkl","rb")); ci=pickle.load(open(ROOT/"cellinfo.pkl","rb"))
LRS=[0.003125,0.00625,0.0125,0.025,0.05,0.1,0.2,0.4]; BSS=[16,32,64,128,256,512]
def table(m,s):
    T=np.empty((4,)*6+(8,6))
    for ops in itertools.product(range(4),repeat=6):
        h=ci["hash"][f"{ops[0]}|{ops[1]}{ops[2]}|{ops[3]}{ops[4]}{ops[5]}"]
        for i,lr in enumerate(LRS):
            for j,bs in enumerate(BSS): T[ops+(i,j)]=bench[m][(h,lr,bs,s)]
    return T
def signs(B):
    k=B.shape[-1]; return np.stack([np.sign(B[...,i]-B[...,j]) for i in range(k) for j in range(i+1,k)],-1)
def d_rank(F,g,v):
    S=signs(np.moveaxis(F,(v,g),(-2,-1))); k=S.shape[-2]
    return float(sum((S[...,a,:]!=S[...,b,:]).any(-1).mean() for a in range(k) for b in range(a+1,k))/(k*(k-1)/2))
for m,sg in (("valid_acc_11",-1),("total_trainval_time",1)):
    F=sg*sum(table(m,s) for s in (222,555,888))/3
    D=np.array([[0 if g==v else d_rank(F,g,v) for v in range(8)] for g in range(8)])
    off=D[~np.eye(8,dtype=bool)]
    print(m,"3-seed mean: ordered pairs with D_rank=0:",int((off==0).sum()),"/56; min D_rank:",round(off.min(),3), "; unordered pairs without edge (D=0 both ways):", sum(D[g,v]==0 and D[v,g]==0 for g in range(8) for v in range(g+1,8)),"/28")
