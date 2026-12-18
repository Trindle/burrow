import os,sys;TD=os.path.dirname(os.path.abspath(sys.argv[0]))+'/'
CART=os.environ.get('CART',TD+'../burrow_stage3.p8')
exec(open(TD+'harness.py').read())
import random
random.seed(2)
new(); g.abil=63; tp(4,8,60,96)
print('boss?', g.boss is not None, 'track', g.track)
hits=[];hurts=[];phs={};maxb=[0]
for i in range(12000):
    b=g.boss
    if b is None: break
    p=g.p
    k=[]
    bx=b.x+4
    if b.st==3:
        # go stomp it
        if abs(p.x-bx)>3: k=[1] if p.x<bx else [0]
        if abs(p.x-bx)<14 and p.grnd: k.append(4)
        elif not p.grnd and p.vy<0: k.append(4)
    elif b.st==2:
        k=[4]   # jump the shockwave
    else:
        # keep away from it horizontally
        if abs(p.x-bx)<30: k=[0] if p.x<bx else [1]
    frame(k)
    if g.p.hp<3: hurts.append(i); g.p.hp=9
    if g.boss and g.boss.ph and g.boss.ph not in phs: phs[g.boss.ph]=i
    nb=sum(1 for e in g.enemies.values()) if g.enemies else 0
    maxb[0]=max(maxb[0],nb)
    if g.boss and g.boss.hp not in hits: hits.append(g.boss.hp)
print('frames',i,'boss hp seen',hits,'bossdead',g.bossdead,'player',st())
for _ in range(200): frame()
print('state',g.state)
print('hurts',len(hurts),'phase start frames',phs,'max bats',maxb)
# heart drops: force a drop and pick it up
new(); g.abil=63; tp(4,8,60,96)
g.p.hp=1
add=L.eval("function(x,y) add(drops,{x=x,y=y,vy=-1,t=420}) end")
add(62,40)
for i in range(120): frame([])
print('after drop: hp',g.p.hp,'drops left',len(list(g.drops.values())))
