from firstcheck import *
from functools import lru_cache
@lru_cache(None)
def hk(q):
    H=HK(q)
    return H,H.choose()

from collections import Counter,defaultdict
def table(q):
    H,d=hk(q)
    impossible=set(e for row in d['core']for e in H.keys(row))
    # Keep the competing choices explicit.
    forb=defaultdict(int);wild=d['options']
    for i,row in enumerate(wild):
        for x in H.keys(row):forb[x]|=1<<i
    P=[p for p in H.pts if p<q**3];u=H.pts
    idx={x:i for i,x in enumerate(u)};v={p:i for i,p in enumerate(P)}
    lines=[]
    for j in range(gauss(q,4,2)):
        a,b=grass(q,4,2,j);sig=[(idx[r],s)for r,s in H.secants(a,b)]
        allowed=[(v[p],[forb[(p,s)] for r,s in sig])for p in P if all((p,s)not in impossible for r,s in sig)]
        assert allowed
        lines.append((a,b,[r for r,s in sig],allowed))
    return P,u,lines
def sections(q):
    H,d=hk(q);G=H.pts;m=len(G)
    def cycle(z):
        t=1;r=0
        while True:
            r+=1;t=H.mul(t,z)
            if t<q:return r
    alpha=next(z for z in G if cycle(z)==m)
    v=[1]
    for i in range(m-1):v.append(H.nr[H.mul(v[-1],alpha)])
    assert len(set(v))==m
    log=dict(zip(v,range(m)))
    P,A,lines=table(q)
    groups=defaultdict(list)
    for i,line in enumerate(lines):
        a,b,r,options=line
        groups[tuple(k for k,_ in options)].append(i)
    reg=[];short=[]
    for C,I in sorted(groups.items()):
        if len(C)==1:short=[(i,C[0])for i in I];continue
        D=sorted(log[A[j]]for j in lines[I[0]][2])
        assert len(C)==len(D)==q+1 and len(I)==m
        pos={tuple(sorted((x+t)%m for x in D)):t for t in range(m)}
        ids=[-1]*m
        for i in I:ids[pos[tuple(sorted(log[A[j]]for j in lines[i][2]))]]=i
        assert set(ids)==set(I)
        reg.append((list(C),D,ids))
    assert len(short)==q*q+1 and len(reg)==q
    return P,A,lines,reg,short
def materialize(q,path,output):
    P,u,L,R,st=sections(q);m=len(u)
    seeds=[list(map(int,row.split()))for row in Path(path).read_text().splitlines()]
    assert len(seeds)==q
    for t in seeds:
        n0=t.pop(0)
        assert n0==len(t)
    h=hk(q)[1];rng=random.Random(11907);best=[]
    for trial in range(100):
        sel=st[:];allow=[(1<<(q*q))-1]*m
        for (C,D,ids),S in zip(R,seeds):
            assert len({(x+d)%m for x in S for d in D})==len(S)*(q+1)
            order=C[:];offset=0
            if trial:offset=rng.randrange(m);rng.shuffle(order)
            for c,d in zip(order,D):
                for t in S:
                    l=ids[(t+d+offset)%m];_,_,r,opts=L[l]
                    bad=dict(opts)[c];j=next(j for j,x in enumerate(bad) if x)
                    v=r[j]
                    if allow[v]&~bad[j]:allow[v]&=~bad[j];sel.append((l,c))
        if len(sel)>len(best):best=sel;ok=allow
        if len(best)==len(st)+(q+1)*sum(map(len,seeds)):break
    n=dict(h,select=[(x&-x).bit_length()-1 for x in ok],E=[[P[c],*L[i][:2]]for i,c in sorted(best)])
    count=check_hk(q,n)['total']
    if output:Path(output).write_text(json.dumps(n,separators=(',',':'))+'\n')
    print(q,list(map(len,seeds)),len(best),count,'trial',trial,flush=True)

if __name__=='__main__':
    q=int(sys.argv[1])
    materialize(q,sys.argv[2],sys.argv[3])
