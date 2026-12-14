from hk import *
def check_hk(q,data):
    H=HK(q)
    assert H.W==data['W'] and H.F.f==data['f']
    assert len(H.pts)==gauss(q,4,1)==len(data['select'])
    # At right point 1 sort the lines that project to a point. Every
    # t=2 projection is accounted for by the removed coset u+Z.
    base=set();opts=[]
    for idx,row in enumerate(data['core']+data['options']):
        a,b,x,y,u=row
        assert all(0<v<q**3 for v in [a,b]) and 0<u<q**4 and u not in H.emb
        assert a!=b and H.nr[a]==a and H.nr[b]==b
        h=H.alt(H.emb[a],H.emb[b]);assert h
        assert all(H.mul(z,h)==H.alt(u,H.emb[v]) for v,z in [(a,x),(b,y)])
        # The map u -> (delta(u,a),delta(u,b)) mod h has exactly Z
        # as kernel. Coinciding projection-2 lines require equal such maps.
        obs=set(H.keys(row));assert len(obs)==q+1
        if idx<len(data['core']):
            assert not obs&base
            base.update(obs)
        else:
            assert not obs&base
            opts.append(obs)
    assert len(opts)==q*q and len(data['core'])==q**3+q
    used={r:set() for r in H.pts}
    taken=set();lines=set()
    for p,a,b in data['E']:
        assert H.nr[p]==p and 0<p<q**3 and a and b and H.nr[a]==a and H.nr[b]==b
        ray=tuple(sorted(H.on(a,b)))
        assert len(set(ray))==q+1 and ray not in lines and 0 not in ray
        lines.add(ray)
        for r,j in H.secants(a,b):
            assert (p,r) not in taken and (p,j) not in base
            taken.add((p,r));used[r].add((p,j))
    for r,i in zip(H.pts,data['select']):
        assert 0<=i<len(opts) and not opts[i]&used[r]
    count=(q**8-q**3*(q**4-1))+(q**4-1)*(q**3+q+1)+len(lines)
    assert count==size(q,data)
    return dict(total=count,core=len(data['core']),right_points=len(H.pts),lines=len(lines),scalar_spread=q**4)
