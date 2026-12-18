import os,sys;TD=os.path.dirname(os.path.abspath(sys.argv[0]))+'/'
CART=os.environ.get('CART',TD+'../burrow_stage3.p8')
exec(open(TD+'harness.py').read())
# scripted swims through the water rooms the random bot finds hard
def go(keys,n):
    for i in range(n):
        frame(keys)
        if g.msg: g.msg=None
def check(name,room,goal):
    ok=(g.rx,g.ry)==goal
    print(("OK  " if ok else "FAIL")+" "+name, (g.rx,g.ry), "hp", g.p.hp)
new(); g.abil=63; g.enemies=L.table(); tp(14,10,20,8)
go([1],50); go([3],60); go([0],80); go([3],60); go([0],60)
check("sanctum depths -> drowned forge",(14,10),(13,10))
new(); g.abil=63; g.enemies=L.table(); tp(12,10,104,96)
go([0],12); go([2],70); go([0],70); go([0,3],80)
check("sunken pipes -> air pocket",(12,10),(11,10))
new(); g.abil=63; g.enemies=L.table(); tp(9,10,104,96)
go([2],50); go([0,2],110); go([3],50); go([0],60)
check("drowned stair -> well pool",(9,10),(8,10))
