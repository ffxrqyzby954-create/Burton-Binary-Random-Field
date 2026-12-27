"""Small deterministic tests for Binary_Random_Field.tex, Python 3."""
from itertools import product
from fractions import Fraction

def guards():
    words=[(0,0,0,1),(1,1,1,0)]
    for l in (2,3):
        for a,b in product(words,repeat=2):
            assert a[-l:]!=b[:l]
    count=0
    for a,b in product(words,repeat=2):
        for center in (0,1):
            line=a+(center,)+b
            for start in range(1,5):
                assert line[start:start+4] not in words
                count+=1
    print(count,"overlaps through a free bit excluded")

def candidates():
    def block(a):
        x,y=a
        return {(x+i,y+j) for i in range(4) for j in range(4)}
    count=0
    for j in range(1,9):
        base=set.union(*(block((5*i,0)) for i in range(j)))
        for x,y in product(range(-5*j-4,5*j+5),range(-5,6)):
            if y==0 and x%5==0:
                if x==0:
                    continue
                if abs(x)<=5*j:
                    # The start of a later run requires an absent mark.
                    assert max(0,x)-5 in {min(0,x)+5*i for i in range(j)}
                    continue
            other=set.union(*(block((5*i+x,y)) for i in range(j)))
            assert len(other-base)>=4*j
            count+=1
    print(count,"distinct shifted candidate bounds passed")

def triangular():
    # Single-column model. Other columns and lower levels add a fixed
    # vector to the equations. Check every subset of success sites and
    # every pattern of earlier positions in a short strip.
    num=0
    for length in range(1,7):
        for mask in range(1,1<<length):
            sites=[k for k in range(length) if mask>>k&1]
            for shifts in range(1<<(length-1)):
                table=set()
                for bits in range(1<<len(sites)):
                    col=sum(((bits>>i)&1)<<k for i,k in enumerate(sites))
                    value=col
                    for s in range(1,length):
                        if shifts>>(s-1)&1:
                            value^=col<<s
                    table.add(value&mask)
                assert len(table)==1<<len(sites)
                num+=1
    print(num,"triangular maps on successful sites passed")

def cancellation():
    # Two active constraints on a five-bit toy rectangle. The first
    # one uses both sides and a gap bit, the second uses a distinct gap
    # pivot. A third constraint is internal to the left side.
    dist={}
    for a,b,c,d,e in product((0,1),repeat=5):
        terms=[a^c^e,b^c^d^e,a^b]
        mass=Fraction(1,32)
        for t in terms:
            mass*=1+(-1)**t
        dist[a,b,e]=dist.get((a,b,e),0)+mass
    assert sum(dist.values())==1
    for (a,b,e),p in dist.items():
        assert p==Fraction(int(a==b),4)
    print("Normalization and missing-line marginal passed")

if __name__=='__main__':
    guards()
    candidates()
    triangular()
    cancellation()
