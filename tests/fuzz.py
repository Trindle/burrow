import os,sys;TD=os.path.dirname(os.path.abspath(sys.argv[0]))+'/'
CART=os.environ.get('CART',TD+'../burrow_stage2.p8')
exec(open(TD+'reach.py').read().split("tests=[")[0])
import sys; sys.path.insert(0,TD+'..')
from rooms import ROOMS
random.seed(7)
seen=set()
for (x,y) in ROOMS:
    for ab in (0,7,31):
        attempt(x,y,60,40,ab,(99,99),steps=15,chime=random.randint(0,1))
        seen.add((g.rx,g.ry))
print('no crashes in', len(ROOMS), 'rooms; ended in', len(seen), 'distinct rooms')
