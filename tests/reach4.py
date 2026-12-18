import os,sys;TD=os.path.dirname(os.path.abspath(sys.argv[0]))+'/'
CART=os.environ.get('CART',TD+'../burrow_stage3.p8')
exec(open(TD+'reach.py').read().split("tests=[")[0])
import sys
def attempt2(rx,ry,x,y,abil,goal,steps=60,chime=0):
    new(); g.abil=abil; g.chime=chime
    for kk in CRACKED: g.cracked[kk]=True
    if ALLORBS[0]:
        its=g['items']
        for i in range(1,len(its)+1):
            if its[i].k==54: its[i].got=True
    tp(rx,ry,x,y)
    for s in range(steps):
        d=random.choice([[0],[1],[0],[1],[]])
        extra=random.choice([[],[],[2],[3]])
        jh=random.randint(0,22)
        dj=random.random()<0.5
        dash=random.random()<0.15
        slam=random.random()<0.1
        r1=random.randint(0,30) if random.random()<RING else -1
        r2=random.randint(0,40) if random.random()<RING*0.6 else -1
        for f in range(random.randint(10,40)):
            k=list(d)+extra
            if f<jh: k.append(4)
            if dj and jh+3<=f<jh+18: k.append(4)
            if dash and f==jh+5: k.append(5)
            if slam and f==jh+8: k+= [3,5]
            if f==r1 or f==r2: k+=[2,5]
            frame(k)
            if g.msg: g.msg=None
            if goal(): return True
    return False
def R(name,rx,ry,x,y,abil,goal,n=150,chime=0,expect=True):
    if isinstance(goal,tuple):
        tg=goal; goal=lambda: (g.rx,g.ry)==tg
    for i in range(n):
        if attempt2(rx,ry,x,y,abil,goal,chime=chime):
            print(("OK  " if expect else "BAD!")+f" {name} (try {i+1})",flush=True); return
    print(("FAIL" if expect else "ok-blocked")+f" {name}",flush=True)
ALL=31
def got(k): return lambda: any(it.got for it in g.items.values() if it.k==k and it.key==g.rx+g.ry*15) if False else gotk(k)
def gotk(k):
    its=g['items']
    for i in range(1,len(its)+1):
        it=its[i]
        if it.k==k and it.key==g.rx+g.ry*15 and it.got: return True
    return False
group=sys.argv[1]
RING=0.0
CRACKED=[]
ALLORBS=[False]
if group=='lake':
    R("echo->shore",4,3,60,96,15,(5,3))
    R("shore->still water (no bubble)",5,3,20,96,15,(6,3))
    R("still->lily (surface swim)",6,3,20,56,15,(7,3))
    R("lily->far ledge",7,3,20,56,15,(8,3))
    R("far ledge->lily back",8,3,20,64,15,(7,3))
    R("far ledge->far shore",8,3,60,96,15,(9,3))
    R("far shore gem",9,3,20,96,15,lambda: gotk(54))
    R("far ledge->falls shaft",8,3,60,96,15,(8,4))
    R("falls->bubble grotto",8,4,60,96,15,(8,5))
    R("grotto: get orb",8,5,60,96,15,lambda: gotk(54))
    R("grotto->falls up",8,5,60,96,15,(8,4))
    R("falls->far ledge up",8,4,60,96,15,(8,3))
    R("still->lakebed NO bubble",6,3,60,56,31,(6,4),60,expect=False)
    R("still->lakebed bubble",6,3,60,56,63,(6,4))
    R("lily->sunken arch NO bubble",7,3,40,56,31,(7,4),60,expect=False)
    R("lakebed->sunken arch",6,4,60,60,63,(7,4))
    R("sunken arch heart",7,4,60,60,63,lambda: gotk(52))
    R("lakebed->drowned hall",6,4,60,90,63,(5,4),400)
    R("drowned gem",5,4,60,60,63,lambda: gotk(54))
    R("drowned->flooded",5,4,60,60,63,(5,5))
    R("ember->flooded->drowned NO bubble",4,5,60,96,31,(5,4),100,expect=False)
    R("lakebed->still up",6,4,60,60,63,(6,3))
    CRACKED[:]=[37]
    R("shard drop->lily (slam)",7,2,40,96,31,(7,3))
if group=='core':
    R("great door->core gate",3,4,100,96,15,(3,5))
    R("core gate->ember",3,5,60,96,15,(4,5))
    R("ember->core gate",4,5,60,96,15,(3,5))
    R("core gate->great door (claws)",3,5,60,96,15,(3,4))
    R("core gate->root heart (slam)",3,5,60,96,31,(3,6))
    R("core gate->root heart NO slam",3,5,60,96,15,(3,6),60,expect=False)
    CRACKED[:]=[78]
    R("root heart->core gate",3,6,60,96,31,(3,5))
    R("root heart->last climb",3,6,60,96,31,(4,6))
    R("last climb->threshold",4,6,10,96,31,(4,7))
    R("last climb->root heart",4,6,10,96,31,(3,6))
    R("threshold->last climb",4,7,60,96,31,(4,6))
    R("threshold seal NO",4,7,60,96,31,(4,8),60,expect=False)
    ALLORBS[0]=True
    R("threshold->heartwood (all orbs)",4,7,60,96,63,(4,8))
    ALLORBS[0]=False
    R("threshold->heartwood NO orbs",4,7,60,96,63,(4,8),60,expect=False)
    R("root heart->core roots",3,6,20,96,31,(3,7))
    R("core roots->root heart",3,7,60,96,31,(3,6))
    R("core roots gem",3,7,60,96,31,lambda: gotk(54))
    R("core roots->chime gate",3,7,20,96,31,(2,7))
    RING=0.5
    R("chime gate->glowcap",2,7,100,96,31,(1,7),600,1)
    RING=0.0
    R("chime gate->glowcap NO chime",2,7,100,96,23,(1,7),60,expect=False)
    R("glowcap->spore well",1,7,100,96,31,(0,7))
    R("glowcap->chime gate",1,7,20,96,31,(2,7),150,1)
    CRACKED[:]=[90]
    R("spore well->mycelium",0,7,60,96,31,(0,6))
    CRACKED[:]=[]
    R("mycelium->spore well (slam)",0,6,60,96,31,(0,7))
if group=='fix2':
    R("still->lakebed NO bubble",6,3,60,56,31,(6,4),100,expect=False)
    R("lily->sunken arch NO bubble",7,3,40,56,31,(7,4),100,expect=False)
    R("shore->lakebed NO bubble",5,3,20,96,31,(6,4),100,expect=False)
    CRACKED[:]=[78]
    R("root heart->core gate",3,6,60,96,31,(3,5))
    CRACKED[:]=[90]
    R("spore well->mycelium",0,7,60,96,31,(0,6))
if group=='fix3':
    R("ember->flooded NO bubble",4,5,60,96,31,(5,5),120,expect=False)
    R("ember->flooded bubble",4,5,60,96,63,(5,5))
    R("flooded->ember bubble",5,5,60,80,63,(4,5))
    R("well bottom up (claws)",0,2,56,96,7,(0,1))
    R("root gate up (claws)",4,4,40,96,7,(4,3))
    R("toggle halls exit (claws)",3,3,88,96,15,(4,3),200,1)
    R("crystal gate->glass bridge (claws)",5,0,20,96,7,(6,0))
    R("echoing heart",6,1,100,96,7,lambda: gotk(52))
    R("last climb->threshold",4,6,10,96,31,(4,7))
    R("threshold->last climb",4,7,60,96,31,(4,6))
    CRACKED[:]=[22]
    R("shard drop back up",7,2,40,96,23,(7,1))
if group=='sky1':
    R("peak->cloud steps",8,0,40,16,23,(9,0))
    R("cloud->meadow",9,0,8,16,23,(10,0))
    R("meadow->crumble climb",10,0,8,40,23,(11,0))
    R("crumble climb->windy peak",11,0,8,96,23,(12,0))
    R("windy->falling garden",12,0,8,24,23,(12,1))
    R("falling->shrine grove",12,1,60,96,23,(11,1))
    R("shrine->thorn gallery",11,1,60,96,23,(10,1))
    R("thorn gallery orb",10,1,100,96,23,lambda: gotk(54))
    R("thorn gallery->spring shaft",10,1,100,96,23,(10,2))
    R("spring shaft->crumble bridge",10,2,60,96,23,(11,2))
    R("bridge->chasm",11,2,8,96,23,(12,2))
    R("chasm->shaft base",12,2,8,96,23,(13,2))
    R("bell tower orb",1,3,60,96,3,lambda: gotk(54))
if group=='sky2':
    R("shaft base->crystal well",13,2,20,96,23,(13,1))
    R("crystal well orb",13,1,24,40,23,lambda: gotk(54))
    R("crystal well->summit",13,1,24,40,23,(13,0))
    R("summit->heart ledge",13,0,40,96,23,(14,0))
    R("heart",14,0,20,96,23,lambda: gotk(52))
    R("heart ledge->thorn drop",14,0,20,96,23,(14,1))
    R("thorn drop->bell garden",14,1,60,8,23,(14,2))
    R("bell garden: chime",14,2,56,24,23,lambda: gotk(51))
    R("bell garden down NO chime",14,2,20,96,23,lambda: (g.rx,g.ry)==(14,3) and g.abil==23,60,expect=False)
    RING=0.5
    R("bell garden down",14,2,20,96,31,(14,3))
    R("lantern->chime steps",14,3,60,96,31,(13,3))
    R("chime steps->misty",13,3,116,96,31,(12,3))
    R("misty orb",12,3,60,96,31,lambda: gotk(54))
    R("misty->spring falls",12,3,8,96,31,(11,3))
    R("spring falls->wind tunnel",11,3,116,96,31,(10,3))
    R("wind tunnel->far shore",10,3,116,96,31,(9,3))
    R("far shore->wind tunnel",9,3,60,96,31,(10,3))
if group=='ember1':
    R("grotto->ember stair",8,5,40,96,31,(8,6))
    R("ember stair->cinder hall",8,6,40,8,31,(8,7))
    R("cinder->ash bridge",8,7,20,96,31,(9,7))
    R("cinder pool down NO bubble",8,7,20,96,31,(8,8),60,expect=False)
    R("ash bridge->magma steps",9,7,8,16,31,(10,7))
    R("magma->chimney top",10,7,8,96,31,(11,7))
    R("chimney top->chimney",11,7,8,16,31,(11,8))
    R("chimney->ember gallery",11,8,60,96,31,(10,8))
    RING=0.5
    R("ember gallery->slag pit",10,8,116,96,31,(9,8),400)
    RING=0.0
    R("slag pit->cinder well (slam)",9,8,100,96,31,(9,9))
    R("slag pit down NO slam",9,8,100,96,15,(9,9),60,expect=False)
    R("cinder well orb",9,9,20,96,31,lambda: gotk(54))
    R("cinder well->furnace",9,9,20,96,31,(10,9))
if group=='ember2':
    R("furnace->bellows",10,9,8,96,31,(11,9))
    R("bellows->forge",11,9,8,96,31,(12,9))
    R("forge->vent climb",12,9,20,96,31,(12,8))
    R("vent->smoke stack",12,8,24,40,31,(12,7))
    R("smoke->ash terrace",12,7,40,96,31,(13,7))
    R("ash terrace->ember gate",13,7,8,24,31,(14,7))
    R("ember gate heart",14,7,20,96,31,lambda: gotk(52))
    R("ember gate->last ember",14,7,20,96,31,(14,8))
    R("last ember->sanctum",14,8,60,8,31,(14,9))
    R("sanctum: bubble",14,9,60,24,31,lambda: gotk(58))
    R("sanctum dive NO bubble",14,9,100,56,31,lambda: (g.rx,g.ry)==(14,10) and g.abil==31,60,expect=False)
if group=='deep':
    R("sanctum dive",14,9,100,56,63,(14,10))
    R("depths->drowned forge",14,10,20,8,63,(13,10))
    R("drowned forge->pipes",13,10,104,96,63,(12,10))
    R("pipes->air pocket",12,10,104,96,63,(11,10))
    R("air pocket orb",11,10,104,96,63,lambda: gotk(54))
    R("air pocket->kelp",11,10,104,96,63,(10,10))
    R("kelp->drowned stair",10,10,104,96,63,(9,10))
    R("drowned stair->well pool",9,10,104,96,63,(8,10))
    R("well pool->cellar",8,10,104,96,63,(8,9))
    R("cellar->rising pipe",8,9,104,120,63,(8,8))
    R("rising pipe->cinder hall",8,8,104,120,63,(8,7))
    R("cinder->rising pipe (bubble)",8,7,20,96,63,(8,8))
if group=='toggle':
    R("toggle exit NO chime",3,3,100,96,55,(4,3),400,expect=False)
    RING=0.5
    R("toggle exit",3,3,100,96,63,(4,3),600)
    R("toggle exit st1",3,3,100,96,63,(4,3),600,1)
    R("echo -> toggle",4,3,20,16,63,(3,3),300)
if group=='chime_neg':
    R("toggle exit NO chime",3,3,100,96,55,(4,3),150,expect=False)
    R("chime gate NO chime",2,7,4,96,55,(3,7),150,expect=False)
    R("chime gate back NO chime",2,7,116,96,55,(1,7),150,expect=False)
    R("cage gem NO chime",1,6,60,96,55,lambda: gotk(54) and g.rx==1,150,expect=False)
if group=='chime_pos':
    RING=0.5
    R("toggle corridor st1",3,3,4,96,63,lambda: g.rx==3 and g.p.x>=88 and g.p.grnd,400,1)
    R("toggle corridor st0",3,3,4,104,63,lambda: g.rx==3 and g.p.x>=88 and g.p.grnd,400,0)
    R("toggle exit",3,3,100,96,63,(4,3),600)
    R("toggle exit st1",3,3,100,96,63,(4,3),600,1)
    R("echo -> toggle",4,3,20,16,63,(3,3),300)
    R("chime gate",2,7,4,96,63,(3,7),800)
    R("chime gate back",2,7,116,96,63,(1,7),800)
    R("cage gem",1,6,60,96,63,lambda: gotk(54) and g.rx==1,600)
if group=='fix':
    CRACKED[:]=[22]
    R("shard drop back up",7,2,40,96,23,(7,1))
    CRACKED[:]=[46,30]
    R("spore hall->bell tower",1,4,60,96,31,(1,3))
    R("glow stair->well bottom",0,3,60,96,31,(0,2))
    CRACKED[:]=[]
    R("fungal deep gem NO chime",1,6,60,96,23,lambda: gotk(54) and g.rx==1,100,expect=False)
    R("fungal deep gem (chime)",1,6,60,96,31,lambda: gotk(54))
if group=='spire2':
    R("peak: get slam",8,0,20,96,7,lambda: gotk(55))
    R("crystal well->shimmer (up)",7,1,40,96,7,(7,0))
    R("crystal well->shard drop (slam)",7,1,56,96,23,(7,2))
    R("crystal well->shard drop NO slam",7,1,56,96,7,(7,2),60,expect=False)
    CRACKED[:]=[22]
    R("shard drop back up",7,2,40,96,23,(7,1))
    R("crystal well->echoing",7,1,40,96,7,(6,1))
    R("echoing heart",6,1,100,96,7,lambda: gotk(52))
    R("echoing->spire foot",6,1,100,96,7,(5,1))
    R("spire foot gem",5,1,60,96,7,lambda: gotk(54))
    R("spire foot->cache->cracked hall",5,1,60,96,7,(3,1))
    R("cracked hall->cache NO dash",3,1,60,96,1,lambda: (g.rx,g.ry)==(5,1) and g.abil==1,60,expect=False)
if group=='fungal2':
    CRACKED[:]=[46,30]
    R("spore hall->bell tower",1,4,60,96,31,(1,3))
    R("glow stair->well bottom",0,3,60,96,31,(0,2))
    R("grotto heart",2,4,100,88,31,lambda: gotk(52))
    R("spore lift->root maze",2,5,60,96,31,(2,6))
    R("root maze->spore lift",2,6,60,96,31,(2,5))
    R("root maze->fungal deep",2,6,60,96,31,(1,6))
    R("fungal deep gem (chime)",1,6,60,96,31,lambda: gotk(54))
    R("fungal deep gem NO chime",1,6,60,96,23,lambda: gotk(54) and g.rx==1,60,expect=False)
    R("fungal deep->mycelium",1,6,60,96,31,(0,6))
    R("mycelium gem",0,6,100,96,31,lambda: gotk(54))
    R("mycelium->fungal deep",0,6,100,96,31,(1,6))
    R("fungal deep->root maze",1,6,100,96,31,(2,6))
if group=='spire':
    R("lookout->crystal gate",4,0,60,96,1,(5,0))
    R("crystal gate->glass bridge (claws)",5,0,20,96,7,(6,0))
    R("crystal gate->glass bridge NO claws",5,0,20,96,3,(6,0),60,expect=False)
    R("glass bridge->shimmer",6,0,0,24,7,(7,0))
    R("glass bridge back",6,0,108,24,7,(5,0))
    R("shimmer->peak",7,0,40,96,7,(8,0))
    R("shimmer up to bridge ledge",7,0,40,96,7,(6,0))
    R("peak: get slam",8,0,20,96,7,lambda: gotk(55))
    R("shimmer->crystal well",7,0,56,96,7,(7,1))
    R("crystal well->shimmer (up)",7,1,40,96,7,(7,0))
    R("crystal well->shard drop (slam)",7,1,56,96,23,(7,2))
    R("crystal well->shard drop NO slam",7,1,56,96,7,(7,2),60,expect=False)
    CRACKED[:]=[22]
    R("shard drop back up",7,2,40,96,23,(7,1))
    CRACKED[:]=[]
    R("crystal well->echoing",7,1,40,96,7,(6,1))
    R("echoing heart",6,1,100,96,7,lambda: gotk(52))
    R("echoing->spire foot",6,1,100,96,7,(5,1))
    R("spire foot gem",5,1,60,96,7,lambda: gotk(54))
    R("spire foot->cache->cracked hall",5,1,60,96,7,(3,1))
    R("cracked hall->cache NO dash",3,1,60,96,1,lambda: (g.rx,g.ry)==(5,1) and g.abil==1,60,expect=False)
if group=='fungal':
    R("bell tower->spore hall (slam)",1,3,30,96,31,(1,4))
    CRACKED[:]=[46,30]
    R("spore hall->bell tower",1,4,60,96,31,(1,3))
    R("spore hall->cap grove",1,4,60,96,31,(0,4))
    R("cap grove->glow stair",0,4,60,96,31,(0,3))
    R("glow stair->well bottom",0,3,60,96,31,(0,2))
    R("well bottom->glow stair (slam)",0,2,20,96,31,(0,3))
    R("cap grove->drip",0,4,60,96,31,(0,5))
    R("drip->cap grove",0,5,60,96,31,(0,4))
    R("drip->bounce",0,5,60,96,31,(1,5))
    R("bounce->spore lift",1,5,0,96,31,(2,5))
    R("spore lift->bounce",2,5,60,96,31,(1,5))
    R("spore lift->grotto",2,5,60,96,31,(2,4))
    R("grotto heart",2,4,100,88,31,lambda: gotk(52))
    R("spore lift->root maze",2,5,60,96,31,(2,6))
    R("root maze->spore lift",2,6,60,96,31,(2,5))
    R("root maze->fungal deep",2,6,60,96,31,(1,6))
    R("fungal deep gem (chime)",1,6,60,96,31,lambda: gotk(54))
    R("fungal deep gem NO chime",1,6,60,96,23,lambda: gotk(54) and g.rx==1,60,expect=False)
    R("fungal deep->mycelium",1,6,60,96,31,(0,6))
    R("mycelium gem",0,6,100,96,31,lambda: gotk(54))
    R("mycelium->fungal deep",0,6,100,96,31,(1,6))
    R("fungal deep->root maze",1,6,100,96,31,(2,6))
