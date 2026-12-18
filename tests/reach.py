import os,sys;TD=os.path.dirname(os.path.abspath(sys.argv[0]))+'/'
CART=os.environ.get('CART',TD+'../burrow_stage3.p8')
exec(open(TD+'harness.py').read())
import random, sys
random.seed(1)
def attempt(rx,ry,x,y,abil,target,steps=60,chime=0):
    new(); g.abil=abil; g.chime=chime; tp(rx,ry,x,y)
    for s in range(steps):
        d=random.choice([[0],[1],[0],[1],[]])
        extra=random.choice([[],[],[2],[3]])
        jh=random.randint(0,22)
        dj=random.random()<0.5
        dash=random.random()<0.15
        for f in range(random.randint(10,40)):
            k=list(d)+extra
            if f<jh: k.append(4)
            if dj and jh+3<=f<jh+18: k.append(4)
            if dash and f==jh+5: k.append(5)
            frame(k)
            if g.msg: g.msg=None
            if (g.rx,g.ry)==target: return True
    return False
def reach(name,rx,ry,x,y,abil,target,n=150,chime=0):
    for i in range(n):
        if attempt(rx,ry,x,y,abil,target,chime=chime):
            print(f"OK   {name} (try {i+1})"); return
    print(f"FAIL {name}")
tests=[
 ("1,1 up to 1,0 (no abil)",1,1,100,96,0,(1,0)),
 ("2,1 up to 2,0 (no abil)",2,1,40,96,0,(2,0)),
 ("3,1 up to 3,0 (dj)",3,1,40,96,1,(3,0)),
 ("3,2 up to 3,1 (dj)",3,2,40,96,1,(3,1)),
 ("3,0 back to 2,0 (dj)",3,0,60,96,1,(2,0)),
 ("4,0 back to 3,0 (dj)",4,0,60,96,1,(3,0)),
 ("2,2 left to 1,2 (dj+dash)",2,2,60,96,3,(1,2)),
 ("1,2 back to 2,2 (dj+dash)",1,2,100,96,3,(2,2)),
 ("1,2 left to 0,2 (dj)",1,2,100,48,3,(0,2)),
 ("2,3 up to 2,2 (dj+dash)",2,3,60,96,3,(2,2)),
 ("1,3 back to 2,3",1,3,40,96,3,(2,3)),
 ("4,4 up to 4,3 (claws)",4,4,40,96,7,(4,3)),
 ("4,3 back to 3,3 (claws)",4,3,60,96,15,(3,3),150,1),
]
only=sys.argv[1:] 
for t in tests:
    if only and not any(o in t[0] for o in only): continue
    reach(*t)
