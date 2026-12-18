import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rooms import ROOMS, ZONES

SPR = {
 1: ["07000070","07700770","07777770","77177177","77777777","7e7777e7","06777760","07000070"],
 2: ["00000000","07000070","07700770","07777770","77177177","7e7777e7","06777760","00700700"],
 3: ["07000070","07000070","07700770","07777770","77177177","7e7777e7","06777760","00700700"],
 4: ["70000007","07000070","07777770","77177177","77777777","7e7777e7","06777760","07000070"],
 16:["bbbbbbbb","b3bbb3b3","63655351","11111111","66616666","55516555","55516555","11111111"],
 17:["66666661","65555551","65555551","11111111","66616666","55516555","55516555","11111111"],
 18:["9a9999a9","44444444","04000040","00400400","00000000","00000000","00000000","00000000"],
 19:["00000000","00000000","00000000","00000000","06000600","06600660","67606760","66666666"],
 20:["00000000","00000000","00000000","000e0000","00eae000","000e0000","000b0000","00b3b000"],
 21:["00000000","00000000","00000000","00000000","00000000","00000000","0b0b00b0","3b3bb3b0"],
 23:["22220222","22220222","22220222","00000000","20222222","20222222","20222222","00000000"],
 24:["00b30000","000b3000","00b30000","000b0000","00b30000","0003b000","000b0000","00b30000"],
 22:["5555d551","555d5551","5dd55dd1","d1111d11","5d5155d5","5551d555","555d1555","11111111"],
 34:["00000000","000c0000","00c7c000","00c7c000","0cc7cc00","0c777c00","0cc7cc00","00ccc000"],
 35:["00000000","00000000","00888000","08e8e800","88888880","00070000","00070000","00777000"],
 55:["00000000","00666600","06777660","06766660","06666660","05666650","00555500","00000000"],
 44:['00000500', '00005500', '00005050', '00000522', '00022222', '00222222', '02222222', '022aa222'],
 45:['00500000', '00550000', '05050000', '22500000', '22222000', '22222200', '22222220', '222aa220'],
 60:['022a7222', '02e22222', '02222222', '002222dd', '0022dddd', '00022222', '00050500', '00500500'],
 61:['222a7220', '22222e20', '22222220', 'dd222200', 'dddd2200', '22222000', '00505000', '00500500'],
 32:["1c111111","11111c11","111c1111","c1111111","1111c111","11c11111","1111111c","111c1111"],
 33:["7c77cc77","c1cc11cc","111c1111","c1111111","1111c111","11c11111","1111111c","111c1111"],
 37:["dd1dd1dd","d2d22d2d","1d2dd2d1","d2d77d2d","d2d77d2d","1d2dd2d1","d2d22d2d","dd1dd1dd"],
 58:["00000000","000cc000","00c77c00","0c7cc7c0","0cccc7c0","00cccc00","000cc000","00000000"],
 62:["00000000","00500500","00222200","02a22a20","02222220","002dd200","00500500","00000000"],
 36:["7666666d","6c7cccc5","6cc7ccc5","6ccc7cc5","6cccc7c5","6ccccc75","6cccccc5","d5555555"],
 25:["6666d661","65d55551","655d5d51","1111d111","666d6666","55d16555","5d516d55","11111111"],
 26:["eeeeeee2","e7777ee2","e7eeeee2","e7eeeee2","eeeeeee2","eeeeeee2","eeeeeee2","22222222"],
 27:["ccccccc1","c7777cc1","c7ccccc1","c7ccccc1","ccccccc1","ccccccc1","ccccccc1","11111111"],
 28:["e0e0e0e0","0000000e","e0000000","0000000e","e0000000","0000000e","e0000000","0e0e0e0e"],
 29:["c0c0c0c0","0000000c","c0000000","0000000c","c0000000","0000000c","c0000000","0c0c0c0c"],
 30:["d6666665","d6555565","d6577565","d6566565","d6577565","d6555565","d6666665","d5555555"],
 31:["00aaaa00","0a9999a0","a977779a","a970079a","a970079a","a977779a","0a9999a0","00aaaa00"],
 40:["00000000","00000000","00888800","08288280","88888878","88288818","08888880","05050500"],
 41:["00000000","00000000","00888800","08288280","88888878","88288818","08888880","00505050"],
 42:["d000000d","dd0000dd","ddd22ddd","0d2222d0","02722720","00222200","00000000","00000000"],
 43:["00000000","00000000","00022000","0d2222d0","d272272d","d022220d","d000000d","00000000"],
 48:["00000070","00000770","00007c70","0007c700","007c7000","07c70000","07700000","70000000"],
 49:["00000000","00999000","00999000","00999000","00999990","09999999","04444444","00000000"],
 50:["00000000","0b0b0b00","0b0b0b00","0b0b0b00","0bbbbb00","0bbbbb00","00bbb000","00000000"],
 51:["00090000","00999000","09a99900","09a99900","09a99900","99999990","00040000","00000000"],
 52:["00000000","08800880","8e888888","8e888888","88888888","08888880","00888800","00088000"],
 53:["00099000","009aa900","009aa900","00099000","00666600","00655600","06666660","65555556"],
 54:["00000000","00077000","007cc700","07cccc70","0cccccc0","00cccc00","000cc000","00000000"],
    5:["00000000","00000000","00000000","08888880","00666600","06000060","00666600","05555550"],
    7:["44444444","49999994","94444449","49999994","44444444","94949494","49494949","44444444"],
    8:["44404444","49909994","94044409","49990994","44404404","94940494","40494049","44404444"],
    9:["000cc000","00c77c00","0cc7ccc0","cccccccc","0cccccc0","00cccc00","000cc000","00000000"],
    10:["00000000","50000005","05555550","00566500","55588555","05555550","50500505","05000050"],
    11:["00000000","05000050","50555505","00566500","05588550","50555505","05000050","50000005"],
    12:["00000000","07070700","00777000","07767700","00777000","07070700","00000000","00000000"],
    38:["06000060","00655600","06555560","05588550","05588550","06555560","00655600","06000060"],
    39:["00066000","00555500","05555550","65588556","65588556","05555550","00555500","00066000"],
    46:["00000000","00eeee00","0e7eeee0","eeeee7ee","0eeeeee0","001ff100","00ffff00","00ffff00"],
    47:["00000000","00000000","00eeee00","0e7eee70","eeeeeeee","001ff100","00ffff00","00ffff00"],
    59:["00000000","00000000","000bb000","00bbab00","00babb00","000bb000","00000000","00000000"],
 56:["08808800","8e888880","88888880","08888800","00888000","00080000","00000000","00000000"],
 57:["05505500","50050050","50000050","05000500","00505000","00050000","00000000","00000000"],
}
FLAGS = {7:1, 8:1, 16:1, 17:1, 18:2, 19:4, 22:1, 25:1, 26:17, 27:17, 30:1, 32:8, 33:8, 37:1, 36:17, 10:32, 38:32, 39:32, 40:32, 42:32, 46:32}
CH = {'-':18,'^':19,'f':20,'t':21,'b':23,'v':24,'.':0,'P':0,'c':25,'p':26,'q':29,
      'D':30,'E':31,'S':53,'B':40,'W':42,'1':48,'2':49,'3':50,'4':51,'H':52,'G':54,'h':22,'5':55,'w':32,'X':37,'6':58,'K':62,'g':36,'O':38,'I':39,'M':46,'J':5,'C':7,'Z':9,'A':10}

ITEMS = (48,49,50,51,52,54,55,58)
SOLIDS = set(k for k,v in FLAGS.items() if v & 1) - {22, 25, 37}
grids = {}
for (wx, wy), (name, txt) in ROOMS.items():
    rows = txt.strip("\n").split("\n")
    assert len(rows) == 16, (wx, wy, len(rows))
    grid = []
    for y, r in enumerate(rows):
        assert len(r) == 16, (wx, wy, y, r, len(r))
        row = []
        for x, c in enumerate(r):
            if c == '#':
                above = rows[y-1][x] if y > 0 else '#'
                v = 16 if above not in '#ch' else 17
            elif c == 'w':
                above = rows[y-1][x] if y > 0 else 'w'
                v = 32 if above in 'w#' else 33
            else:
                v = CH[c]
            row.append(v)
        grid.append(row)
    grids[(wx, wy)] = grid

# check that room exits line up
warn = 0
for (wx, wy), gr in grids.items():
    for dx, dy in ((1,0),(0,1)):
        nb = grids.get((wx+dx, wy+dy))
        if nb is None: continue
        for i in range(16):
            a = gr[i][15] if dx else gr[15][i]
            b = nb[i][0] if dx else nb[0][i]
            if a in (26,27,28,29) or b in (26,27,28,29): continue
            if (a not in SOLIDS) != (b not in SOLIDS):
                print("MISMATCH", (wx,wy), "->", (wx+dx,wy+dy), "index", i); warn += 1
    edges = [[gr[i][0] for i in range(16)], [gr[i][15] for i in range(16)], gr[0], gr[15]]
    for side in range(4):
        nbk = [(wx-1,wy),(wx+1,wy),(wx,wy-1),(wx,wy+1)][side]
        if nbk not in grids and any(v not in SOLIDS for v in edges[side]):
            print("OPEN EDGE to nowhere", (wx,wy), ["left","right","top","bottom"][side])
assert warn == 0

# items keep their save slots: rooms added later go after the rest
from rooms import EMBER, DEEP
LATER = set(EMBER) | set(DEEP)
order = sorted(range(225), key=lambda k: ((k % 15, k // 15) in LATER, k))
items = []
for key in order:
    k2 = (key % 15, key // 15)
    if k2 not in grids: continue
    gr = grids[k2]
    for y in range(16):
        for x in range(16):
            if gr[y][x] in ITEMS:
                items.append("%d,%d,%d,%d" % (key, x*8, y*8, gr[y][x]))
                gr[y][x] = 0
assert len(items) <= 150

used = sorted(set(v for gr in grids.values() for r in gr for v in r))
assert len(used) <= 30, used
pidx = {v: i for i, v in enumerate(used)}
data = bytearray(450)
for key in range(225):
    k2 = (key % 15, key // 15)
    if k2 not in grids: continue
    off = len(data)
    data[key*2] = off & 255; data[key*2+1] = off >> 8
    flat = [v for r in grids[k2] for v in r]
    # each byte: low 5 bits = tile palette index, top 3 = run-1.
    # index 30 copies the row above for run tiles, 31 for run*8.
    i = 0
    while i < 256:
        v = flat[i]; n = 1
        while i+n < 256 and flat[i+n] == v and n < 8: n += 1
        c = 0
        while i >= 16 and i+c < 256 and flat[i+c] == flat[i+c-16] and c < 64: c += 1
        if c >= 8 and (c // 8) * 8 > n:
            c = (c // 8) * 8
            data.append(31 | (c//8 - 1) << 5); i += c
        elif c > n:
            c = min(c, 8)
            data.append(30 | (c - 1) << 5); i += c
        else:
            data.append(pidx[v] | (n-1) << 5); i += n
assert len(data) <= 6144, len(data)
print("room data bytes", len(data), "avg", (len(data)-450)//len(grids))
names = {k[0]+k[1]*15: v[0] for k, v in ROOMS.items()}
zones = "".join(str(ZONES.get((k%15, k//15), 0)) for k in range(225))
bosskey = [k[0]+k[1]*15 for k, v in ROOMS.items() if 'K' in v[1]][0]
mp = [[0]*128 for _ in range(32)]

gfx = [["0"]*128 for _ in range(128)]
for n_, rows in SPR.items():
    assert n_ < 64
    sx, sy = (n_ % 16)*8, (n_ // 16)*8
    for y, r in enumerate(rows):
        assert len(r) == 8, (n_, r)
        for x, c in enumerate(r):
            gfx[sy+y][sx+x] = c
# room data lives at 0x0800..0x1fff (gfx rows 32..127)
for i, byte in enumerate(data):
    addr = 0x800 + i
    gy, bx = addr // 64, addr % 64
    gfx[gy][2*bx] = "%x" % (byte & 15)
    gfx[gy][2*bx+1] = "%x" % (byte >> 4)

gff = [0]*256
for k, v in FLAGS.items():
    gff[k] = v

def sfx_line(speed, notes):
    notes = notes + ["00000"]*(32-len(notes))
    assert len(notes) == 32
    return "00%02x0000" % speed + "".join(notes)

def n(p, w, v, e=0):
    assert 0 <= p <= 63
    return "%02x%x%x%x" % (p, w, v, e)

sfx = [
 sfx_line(2, ["18050","1d050","22040","27030"]),                 # 0 jump
 sfx_line(2, ["0c620","08610"]),                                 # 1 land
 sfx_line(4, ["24250","20250","1c240","18230","14220","10210"]), # 2 hurt
 sfx_line(2, ["30640","2c640","28630","24620","20610"]),         # 3 dash
 sfx_line(3, ["14350","18350","20340"]),                         # 4 stomp
 sfx_line(6, ["24050","28050","2b050","30050","2b040","30050","30040","30030"]),  # 5 item
 sfx_line(5, ["30050","2b050","34050","37040","37030"]),         # 6 save
 sfx_line(8, ["3c050","3c040","3c030","3c020","3c010"]),         # 7 chime
 sfx_line(3, ["10440","0c430"]),                                 # 8 bonk
 sfx_line(3, ["1c660","18650","14640","10630"]),                 # 9 break
 sfx_line(2, ["20050","25050","2a040","2f030"]),                 # 10 double jump
]
while len(sfx) < 16:
    sfx.append(sfx_line(16, []))

# ---------------- music ----------------
# track 0 (surface): 8 patterns, 2 chords each (16 steps per chord)
# track 1 (deep):    4 patterns, 1 chord each (32 steps), slow + sparse
CH_ = {'Am':(33,[45,48,52,57]),'F':(29,[41,45,48,53]),'C':(24,[48,52,55,60]),
       'G':(31,[43,47,50,55]),'E':(28,[44,47,52,56]),'Em':(28,[43,47,52,55]),
       'Dm':(26,[41,45,50,53])}
T0 = [  # (chord, melody[(pitch|None, steps)], section)
 ('Am',[(52,4),(48,2),(50,2),(52,4),(55,4)],'a'),
 ('F', [(57,6),(55,2),(53,4),(52,4)],'a'),
 ('C', [(52,4),(55,4),(60,6),(59,2)],'a'),
 ('G', [(57,4),(55,4),(50,8)],'a'),
 ('Am',[(52,4),(48,2),(50,2),(52,4),(57,4)],'a'),
 ('F', [(60,6),(59,2),(57,4),(53,4)],'a'),
 ('C', [(55,4),(52,4),(55,4),(60,4)],'a'),
 ('E', [(59,8),(56,4),(59,4)],'a'),
 ('F', [(57,2),(60,2),(57,2),(53,2),(55,8)],'b'),
 ('G', [(59,2),(62,2),(59,2),(55,2),(57,8)],'b'),
 ('Em',[(55,4),(52,4),(59,8)],'b'),
 ('Am',[(57,12),(None,4)],'b'),
 ('Dm',[(53,4),(57,4),(62,4),(60,4)],'b'),
 ('G', [(59,4),(55,4),(62,8)],'b'),
 ('C', [(60,4),(55,4),(52,4),(55,4)],'b'),
 ('E', [(56,4),(59,4),(62,4),(56,4)],'b'),
]
def mel(notes, w, v):
    out=[]
    for pch,ln in notes:
        if pch is None: out += ["00000"]*ln; continue
        for i in range(ln):
            last = (i==ln-1 and ln>1)
            out.append(n(pch,w,v-1 if last else v,5 if last else 0))
    return out
def bass0(ch, sec):
    r=CH_[ch][0]; out=[]
    if sec=='a':
        for off in [0,12,7,12,0,12,7,12]:
            out += [n(r+off,0,5), n(r+off,0,3)]
    else:
        for off,ln in [(0,6),(7,2),(0,6),(12,2)]:
            out += [n(r+off,0,5)]*(ln-1) + [n(r+off,0,3,5)]
    return out
def drums0(ch, sec, i):
    tones=CH_[ch][1]; out=[]
    for st in range(16):
        if st in (0,8):   out.append(n(24,0,6,3))            # kick (falling triangle)
        elif st in (4,12) and sec=='b': out.append(n(38,6,4,5))  # snare (noise)
        elif st%2==0:     out.append(n(58,6,1,5))            # hat
        else:             out.append(n(tones[(st//2+i)%4]+12 if tones[(st//2+i)%4]+12<=63 else tones[(st//2+i)%4],4,1))
    return out
for pi in range(8):
    L=[];B=[];D=[]
    for half in range(2):
        idx=pi*2+half
        ch,m,sec=T0[idx]
        L+=mel(m,5,3); B+=bass0(ch,sec); D+=drums0(ch,sec,idx)
    sfx += [sfx_line(13,L), sfx_line(13,B), sfx_line(13,D)]
T1 = [
 ('Am',[(57,8),(59,4),(60,4),(52,16)]),
 ('Dm',[(53,8),(57,8),(55,8),(53,8)]),
 ('F', [(57,8),(55,8),(53,12),(None,4)]),
 ('E', [(52,8),(56,8),(59,16)]),
]
for ch,m in T1:
    r,tones=CH_[ch]
    L=mel(m,0,3)
    B=[n(r,0,3)]*31+[n(r,0,2,5)]
    A=[]
    for st in range(32):
        if st in (0,20): A.append(n(60 if st==0 else 62,0,2,5))   # drips
        elif st%2==0: A.append(n(tones[(st//2)%4],0,1))
        else: A.append("00000")
    sfx += [sfx_line(17,L), sfx_line(17,B), sfx_line(17,A)]
CH_['D']=(26,[50,54,57,62]); CH_['B']=(23,[47,51,54,59])
for pair in [('Em','C'),('D','B'),('Em','C'),('Am','B')]:
    L=[];B=[];D=[]
    for ch in pair:
        r,tones=CH_[ch]
        seq=[tones[0],tones[1],tones[2],tones[3]]
        seq=seq+[x+12 if x+12<=63 else x for x in seq]
        for i in range(8):
            p_=seq[[0,1,2,3,4,3,2,1][i]]
            L+=[n(p_,4,3),n(p_,4,2,5)]
        for i in range(8):
            off=[0,12][i%2]
            B+=[n(r+off,1,4),n(r+off,1,2,5)]
        for st in range(16):
            if st in (0,8): D.append(n(24,0,7,3))
            elif st in (4,12): D.append(n(40,6,5,5))
            elif st%2==0: D.append(n(60,6,2,5))
            else: D.append("00000")
    sfx += [sfx_line(10,L), sfx_line(10,B), sfx_line(10,D)]
while len(sfx) < 64:
    sfx.append(sfx_line(16, []))
assert len(sfx)==64, len(sfx)

music = []
for i in range(8):
    fl = 1 if i == 0 else (2 if i == 7 else 0)
    a = 16 + i*3
    music.append("%02x %02x%02x%02x%02x" % (fl, a, a+1, a+2, 0x40 | 3))
for i in range(4):
    fl = 1 if i == 0 else (2 if i == 3 else 0)
    a = 40 + i*3
    music.append("%02x %02x%02x%02x%02x" % (fl, a, a+1, a+2, 0x40 | 3))
for i in range(4):
    fl = 1 if i == 0 else (2 if i == 3 else 0)
    a = 52 + i*3
    music.append("%02x %02x%02x%02x%02x" % (fl, a, a+1, a+2, 0x40 | 3))
while len(music) < 64:
    music.append("00 41424344")

lua = open(sys.argv[1]).read()
gen = "tpal={" + ",".join(str(v) for v in used) + "}\n"
gen += 'names=split("' + "|".join(names.get(k, "") for k in range(225)) + '","|",false)\n'
gen += "bosskey=%d\n" % bosskey
gen += 'itemstr="' + "|".join(items) + '"\n'
# which sides of each room lead somewhere (1 left 2 right 4 up 8 down)
ex = ""
for key in range(225):
    wx, wy = key % 15, key // 15
    gr = grids.get((wx, wy)); m = 0
    if gr:
        sides = [(-1,0,[gr[i][0] for i in range(16)]),(1,0,[gr[i][15] for i in range(16)]),
                 (0,-1,gr[0]),(0,1,gr[15])]
        for b,(dx,dy,edge) in enumerate(sides):
            if (wx+dx, wy+dy) in grids and any(v not in SOLIDS for v in edge):
                m |= 1 << b
    ex += "%x" % m
gen += 'exits="' + ex + '"\n'
gen += 'zones="' + zones + '"'
lua = lua.replace("--@world@", gen)
out = ["pico-8 cartridge // http://www.pico-8.com", "version 42", "__lua__", lua.rstrip("\n"), "__gfx__"]
out += ["".join(r) for r in gfx]
out += ["__gff__"] + ["".join("%02x" % f for f in gff[i*128:(i+1)*128]) for i in range(2)]
out += ["__map__"] + ["".join("%02x" % v for v in r) for r in mp]
out += ["__sfx__"] + sfx
out += ["__music__"] + music
open(sys.argv[2], "w", newline="\n").write("\n".join(out) + "\n")
json.dump({"data": list(data), "gff": gff}, open(sys.argv[2] + ".json", "w"))
print("ok rooms", len(grids), "items", len(items))
