import os,sys;TD=os.path.dirname(os.path.abspath(sys.argv[0]))+'/'
CART=os.environ.get('CART',TD+'../burrow_stage3.p8')
import lupa, json, copy
D=json.load(open(CART+'.json'))
DATA=D['data']; gff=D['gff']
mp=[[0]*128 for _ in range(64)]
def peek(a):
    a=int(a)-0x800
    return DATA[a] if 0<=a<len(DATA) else 0
def peek2(a): return peek(a)|(peek(int(a)+1)<<8)
cart={}
src=open(CART).read().split('__lua__\n')[1].split('\n__gfx__')[0]
L=lupa.LuaRuntime()
keys=set(); prev=set(); sounds=[]
g=L.globals()
def mget(x,y):
    x,y=int(x),int(y)
    return mp[y][x] if 0<=x<128 and 0<=y<64 else 0
def mset(x,y,v): mp[int(y)][int(x)]=int(v)
g.mget=mget; g.mset=mset; g.peek=peek; g.peek2=peek2
g.fget=lambda n,f: bool(gff[int(n)]>>int(f)&1)
g.btn=lambda b: int(b) in keys
g.btnp=lambda b: int(b) in keys and int(b) not in prev
g.dget=lambda i: cart.get(int(i),0)
def dset(i,v): cart[int(i)]=v
g.dset=dset
g.sfx=lambda n,*a: sounds.append(int(n))
L.execute('''
flr=math.floor abs=math.abs min=math.min max=math.max
function sgn(x) if x<0 then return -1 end return 1 end
function mid(a,b,c) return math.max(math.min(a,b),math.min(math.max(a,b),c)) end
function rnd(x) return math.random()*(x or 1) end
function cos(a) return math.cos(a*2*math.pi) end
function sin(a) return -math.sin(a*2*math.pi) end
function atan2(dx,dy) return (math.atan(-dy,dx)/(2*math.pi))%1 end
function line() end
function add(t,v) t[#t+1]=v return v end
function del(t,v) for i=1,#t do if t[i]==v then table.remove(t,i) return v end end end
function all(t) local c={} if t then for k=1,#t do c[k]=t[k] end end local i=0 return function() i=i+1 return c[i] end end
function band(a,b) return math.tointeger(a)&math.tointeger(b) end function bor(a,b) return math.tointeger(a)|math.tointeger(b) end
function shl(a,b) return math.tointeger(a)<<math.tointeger(b) end
function tonum(s) return tonumber(s) end
function sub(s,a,b) return string.sub(s,a,b) end
function split(s,d,conv) d=d or "," local t={} local i=1 while true do local j=string.find(s,d,i,true) local p=string.sub(s,i,(j or 0)-1) if conv~=false then p=tonumber(p) or p end t[#t+1]=p if not j then break end i=j+#d end return t end
function cartdata() end function menuitem() end function music() end function run() _init() end
function cls() end function map() end function pset() end function print() end function camera() end
function circ() end function pal() end function fillp() end
function sspr() end function spr() end function rectfill() end function rect() end
''')
L.execute(src)
def frame(k=()):
    global prev,keys
    prev=keys; keys=set(k)
    g._update60(); g._draw()
def st():
    p=g.p
    return f"room=({g.rx},{g.ry}) x={p.x} y={p.y} grnd={p.grnd} hp={p.hp} dead={p.dead} climb={p.climb}"
def tp(rx,ry,x,y):
    g.rx,g.ry=rx,ry; g.p.x,g.p.y=x,y; g.p.vx=0; g.p.vy=0; g.p.slam=False; g.enter_room()
    g.safe.rx,g.safe.ry,g.safe.x,g.safe.y=rx,ry,x,y
    g.savekey,g.savex,g.savey=rx+ry*15,x,y
    for _ in range(3): frame()
def new():
    cart.clear()
    g._init(); frame(); frame([4]); frame()
    g.msg=None; g.msg2=None
def run(seq):
    """seq: list of (keys, frames)"""
    for k,n in seq:
        for _ in range(n): frame(k)
def walk_to(x0,tol=2,maxf=400):
    for _ in range(maxf):
        if g.msg: frame([4]); frame(); continue
        x=g.p.x
        if abs(x-x0)<=tol and abs(g.p.vx)<0.5: return
        frame([1] if x<x0 else [0])
def jump_to(tx,frames=40,dj_at=None):
    for i in range(frames):
        x=g.p.x
        k=[4] if not (dj_at is not None and i==dj_at) else []
        if x<tx-1: k.append(1)
        elif x>tx+1: k.append(0)
        frame(k)
    for _ in range(25):
        x=g.p.x
        frame([1] if x<tx-1 else ([0] if x>tx+1 else []))
